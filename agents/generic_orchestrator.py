
"""
Generic QA Orchestrator
========================
Works for ANY web application — just point it at a config file.

Usage:
  python generic_orchestrator.py --config config/inventree.config.json
  python generic_orchestrator.py --config config/example_shopify.config.json
  python generic_orchestrator.py --config my_app.config.json

The config file describes:
  - Target app (URL, login credentials)
  - Requirements sources (URLs, files, text)
  - Pages to capture DOM from
  - URL patterns for page location detection
  - Jira / Confluence settings

The orchestrator then:
  1. Ingests requirements → generates manual test cases
  2. Navigates live pages via Playwright MCP → generates locators.ts
  3. Generates Playwright UI automation scripts
  4. Generates API automation scripts (if API schema provided)
  5. Pushes test cases to Jira
  6. Publishes test plan to Confluence
  7. Executes tests and reports results
"""

import os
import sys
import json
import asyncio
import argparse
from pathlib import Path
from typing import Any

from dotenv import load_dotenv

load_dotenv()


# ─────────────────── Resolve claude CLI path ─────────────────────────────────

def _find_claude_exe() -> str | None:
    """
    Locate the logged-in claude binary.
    Priority:
      1. CLAUDE_CLI_PATH env var (already resolved by a parent process)
      2. claude / claude.exe on PATH
      3. AppData\\Roaming\\Claude\\claude-code\\<latest version>\\claude.exe  (Windows installer)
      4. AppData\\Local\\Programs\\claude\\claude.exe  (alternative installer)
    """
    import shutil

    if override := os.environ.get('CLAUDE_CLI_PATH'):
        return override

    if found := shutil.which('claude'):
        return found

    # Scan all installed versions under AppData\Roaming\Claude\claude-code\
    appdata = os.environ.get('APPDATA', '')
    claude_code_dir = Path(appdata) / 'Claude' / 'claude-code'
    if claude_code_dir.exists():
        # Sort descending so we get the newest version first
        for ver_dir in sorted(claude_code_dir.iterdir(), reverse=True):
            exe = ver_dir / 'claude.exe'
            if exe.is_file():
                return str(exe)

    local_appdata = os.environ.get('LOCALAPPDATA', '')
    alt = Path(local_appdata) / 'Programs' / 'claude' / 'claude.exe'
    if alt.is_file():
        return str(alt)

    return None


CLAUDE_CLI = _find_claude_exe()

# Export immediately so every subprocess spawned from this process inherits it,
# bypassing the bundled claude.exe that ships with claude_agent_sdk.
if CLAUDE_CLI:
    os.environ['CLAUDE_CLI_PATH'] = CLAUDE_CLI


# ─────────────────── Load config ─────────────────────────────────────────────

def load_config(config_path: str) -> dict:
    with open(config_path) as f:
        cfg = json.load(f)

    # Apply env overrides for sensitive fields
    if 'target' in cfg:
        cfg['target']['base_url'] = os.getenv('TARGET_BASE_URL', os.getenv('INVENTREE_BASE_URL', cfg['target'].get('base_url', '')))
        cfg['target']['username'] = os.getenv('TARGET_USERNAME', os.getenv('INVENTREE_USERNAME', cfg['target'].get('username', '')))
        cfg['target']['password'] = os.getenv('TARGET_PASSWORD', os.getenv('INVENTREE_PASSWORD', cfg['target'].get('password', '')))

    return cfg


# ─────────────────── Dynamic tool definitions ─────────────────────────────────

def build_tools(cfg: dict) -> list[dict]:
    app_name = cfg['app']['name']
    return [
        {
            'name': 'ingest_requirements',
            'description': (
                f'Fetches requirements for {app_name} from the configured sources '
                f'(URLs, files, or text). Generates comprehensive UI/manual test cases '
                f'covering the test_areas defined in config. '
                f'Returns path to generated test cases file.'
            ),
            'input_schema': {
                'type': 'object',
                'properties': {
                    'output_file': {'type': 'string', 'description': 'Path to write test cases markdown'},
                },
                'required': [],
            },
        },
        {
            'name': 'capture_dom_and_generate_locators',
            'description': (
                f'Uses Playwright MCP to open a real browser, log in to {app_name}, '
                f'navigate each configured page, inspect the DOM, and generate a '
                f'locators.ts file with robust Playwright selectors. '
                f'Must run before test script generation.'
            ),
            'input_schema': {
                'type': 'object',
                'properties': {
                    'output_file': {'type': 'string'},
                },
                'required': [],
            },
        },
        {
            'name': 'generate_playwright_tests',
            'description': (
                f'Reads the requirements and locators files, then generates '
                f'Playwright TypeScript test specs for {app_name}. '
                f'Covers UI CRUD flows, navigation, form validation, and cross-functional scenarios. '
                f'Writes test files to the automation/ui/tests directory.'
            ),
            'input_schema': {
                'type': 'object',
                'properties': {
                    'requirements_file': {'type': 'string'},
                    'locators_file':     {'type': 'string'},
                    'output_dir':        {'type': 'string'},
                },
                'required': [],
            },
        },
        {
            'name': 'generate_api_tests',
            'description': (
                f'Fetches the API schema for {app_name}, generates pytest API test scripts '
                f'covering CRUD, validation, filtering, auth, and edge cases.'
            ),
            'input_schema': {
                'type': 'object',
                'properties': {
                    'output_dir': {'type': 'string'},
                },
                'required': [],
            },
        },
        {
            'name': 'push_to_jira',
            'description': 'Creates Jira test issues from the generated test cases.',
            'input_schema': {
                'type': 'object',
                'properties': {
                    'test_cases_file': {'type': 'string'},
                },
                'required': [],
            },
        },
        {
            'name': 'publish_to_confluence',
            'description': 'Creates or updates a Confluence page with the test plan.',
            'input_schema': {
                'type': 'object',
                'properties': {
                    'test_cases_file': {'type': 'string'},
                },
                'required': [],
            },
        },
        {
            'name': 'run_tests',
            'description': (
                f'Executes the generated Playwright and/or pytest tests against {app_name}. '
                f'Returns pass/fail counts and failure details.'
            ),
            'input_schema': {
                'type': 'object',
                'properties': {
                    'suite':      {'type': 'string', 'enum': ['ui', 'api', 'all'], 'default': 'all'},
                    'test_filter':{'type': 'string'},
                },
                'required': [],
            },
        },
    ]


# ─────────────────── Tool implementations ─────────────────────────────────────

async def ingest_requirements(cfg: dict, output_file: str = '') -> dict[str, Any]:
    from claude_agent_sdk import query, ClaudeAgentOptions, ResultMessage

    if not output_file:
        app_slug = cfg['app']['name'].lower().replace(' ', '-')
        output_file = f'../test-cases/{app_slug}-ui-manual-tests.md'

    sources = cfg['requirements']['sources']
    source_lines = '\n'.join(
        f'- [{s.get("label", s["value"])}]: {s["value"]}' for s in sources
    )
    test_areas = '\n'.join(f'- {a}' for a in cfg.get('test_areas', ['Full application']))

    prompt = f"""
You are a QA engineer. Fetch requirements for {cfg['app']['name']} from:
{source_lines}

Generate comprehensive UI/manual test cases covering:
{test_areas}

Format as Markdown with columns: TC ID | Area | Summary | Priority | Steps | Expected Result.
Write to: {output_file}
"""

    result = ''
    got_result = False
    try:
        async for msg in query(prompt=prompt, options=ClaudeAgentOptions(
            allowed_tools=['WebFetch', 'Write'],
            permission_mode='acceptEdits',
            cli_path=CLAUDE_CLI,
            stderr=lambda l: print(f'[ingest stderr] {l}', flush=True),
        )):
            if isinstance(msg, ResultMessage):
                got_result = True
                result = msg.result
    except Exception as exc:
        if not got_result:
            raise
        print(f'[ingest] (ignored post-result SDK exception: {exc})', flush=True)

    return {'status': 'success', 'output_file': output_file, 'summary': result[:300]}


async def capture_dom_and_generate_locators(cfg: dict, output_file: str = '') -> dict[str, Any]:
    from claude_agent_sdk import query, ClaudeAgentOptions, ResultMessage

    if not output_file:
        output_file = '../automation/ui/tests/helpers/locators.ts'

    target = cfg['target']
    pages  = cfg.get('pages', [])

    pages_json = json.dumps([
        {'id': p['id'], 'url': target['base_url'] + p['url'].replace('{ID}', 'NEEDS_REAL_ID'), 'desc': p.get('description', '')}
        for p in pages
    ], indent=2)

    prompt = f"""
You are a QA automation engineer.

1. Navigate to {target['base_url']}{target.get('login_url', '/login')} and log in:
   Username: {target['username']}
   Password: {target['password']}

2. For each page below, navigate to it and inspect the DOM.
   For pages with NEEDS_REAL_ID in the URL, first visit the list page to find a real record ID.
   Capture: all inputs (name/id/aria-label/type), all buttons (text/aria/data-*), navigation tabs.

Pages:
{pages_json}

3. Generate a TypeScript locators registry at: {output_file}

Locator priority: data-testid > aria-label > input[name] > stable CSS class > :has-text()
Include: Locators object, TAB_SELECTORS map, BOOL_FIELD_SELECTORS map.
"""

    result = ''
    got_result = False
    try:
        async for msg in query(prompt=prompt, options=ClaudeAgentOptions(
            mcp_servers={'playwright': {'command': 'npx', 'args': ['-y', '@playwright/mcp@latest']}},
            allowed_tools=['Write'],
            permission_mode='acceptEdits',
            cli_path=CLAUDE_CLI,
            stderr=lambda l: print(f'[dom stderr] {l}', flush=True),
        )):
            if isinstance(msg, ResultMessage):
                got_result = True
                result = msg.result
    except Exception as exc:
        if not got_result:
            raise
        print(f'[dom] (ignored post-result SDK exception: {exc})', flush=True)

    return {'status': 'success', 'output_file': output_file}


async def generate_playwright_tests(
    cfg: dict,
    requirements_file: str = '',
    locators_file: str = '',
    output_dir: str = '',
) -> dict[str, Any]:
    from claude_agent_sdk import query, ClaudeAgentOptions, ResultMessage

    app = cfg['app']['name']
    target_url = cfg['target']['base_url']
    test_areas = cfg.get('test_areas', ['Full CRUD workflow'])

    prompt = f"""
You are a Playwright TypeScript expert.

App: {app} ({target_url})
Requirements file: {requirements_file or '../test-cases/ui-manual-tests.md'}
Locators file:     {locators_file or '../automation/ui/tests/helpers/locators.ts'}
Output directory:  {output_dir or '../automation/ui/tests/'}

Read the requirements file and locators file, then generate Playwright test specs for:
{chr(10).join(f'- {a}' for a in test_areas)}

Each spec file should:
- Import from locators.ts (not hardcode selectors)
- Use PageLocationDetector for navigation assertions
- Cover positive, negative, and boundary scenarios
- Have beforeAll/afterAll for test data setup/cleanup via API

Write separate spec files per area to the output directory.
"""

    result = ''
    got_result = False
    try:
        async for msg in query(prompt=prompt, options=ClaudeAgentOptions(
            allowed_tools=['Read', 'Write'],
            permission_mode='acceptEdits',
            cli_path=CLAUDE_CLI,
            stderr=lambda l: print(f'[playwright-gen stderr] {l}', flush=True),
        )):
            if isinstance(msg, ResultMessage):
                got_result = True
                result = msg.result
    except Exception as exc:
        if not got_result:
            raise
        print(f'[playwright-gen] (ignored post-result SDK exception: {exc})', flush=True)

    return {'status': 'success', 'output_dir': output_dir}


async def generate_api_tests(cfg: dict, output_dir: str = '') -> dict[str, Any]:
    from claude_agent_sdk import query, ClaudeAgentOptions, ResultMessage

    api_sources = cfg['requirements'].get('api_schema_sources', [])
    if not api_sources:
        return {'status': 'skipped', 'reason': 'No API schema sources in config'}

    source_urls = '\n'.join(s['value'] for s in api_sources)
    app = cfg['app']['name']
    out = output_dir or '../automation/api/tests/'

    prompt = f"""
You are an API test automation expert.

App: {app}
API schema sources:
{source_urls}

Fetch the API schemas and generate pytest test scripts covering:
- CRUD operations on all main resources
- Filtering, pagination, search
- Field validation (required, nullable, max length)
- Relational integrity
- Auth / unauthorized access
- Edge cases

Write to: {out}
Each file should have a conftest.py fixture for auth token.
"""

    result = ''
    got_result = False
    try:
        async for msg in query(prompt=prompt, options=ClaudeAgentOptions(
            allowed_tools=['WebFetch', 'Write'],
            permission_mode='acceptEdits',
            cli_path=CLAUDE_CLI,
            stderr=lambda l: print(f'[api-gen stderr] {l}', flush=True),
        )):
            if isinstance(msg, ResultMessage):
                got_result = True
                result = msg.result
    except Exception as exc:
        if not got_result:
            raise
        print(f'[api-gen] (ignored post-result SDK exception: {exc})', flush=True)

    return {'status': 'success', 'output_dir': out}


async def push_to_jira(cfg: dict, test_cases_file: str = '') -> dict[str, Any]:
    import sys
    sys.path.insert(0, str(Path(__file__).parent.parent / 'automation' / 'jira-confluence'))
    from jira_client import JiraClient

    jira_cfg = cfg.get('jira', {})
    project_key = jira_cfg.get('project_key', os.getenv('JIRA_PROJECT_KEY', 'QA'))

    jira = JiraClient()
    if not jira.enabled:
        return {'status': 'skipped', 'reason': 'Jira credentials not configured'}

    if not test_cases_file:
        test_cases_file = f'../test-cases/{cfg["app"]["name"].lower().replace(" ", "-")}-ui-manual-tests.md'

    with open(test_cases_file) as f:
        content = f.read()

    keys = await jira.bulk_create_test_cases(content, project_key)
    return {'status': 'success', 'created_issues': keys}


async def publish_to_confluence(cfg: dict, test_cases_file: str = '') -> dict[str, Any]:
    import sys
    sys.path.insert(0, str(Path(__file__).parent.parent / 'automation' / 'jira-confluence'))
    from confluence_client import ConfluenceClient

    conf_cfg = cfg.get('confluence', {})
    space_key  = conf_cfg.get('space_key', os.getenv('CONFLUENCE_SPACE_KEY', 'QA'))
    page_title = conf_cfg.get('page_title', f'{cfg["app"]["name"]} QA Test Plan')

    conf = ConfluenceClient()
    if not conf.enabled:
        return {'status': 'skipped', 'reason': 'Confluence credentials not configured'}

    if not test_cases_file:
        test_cases_file = f'../test-cases/{cfg["app"]["name"].lower().replace(" ", "-")}-ui-manual-tests.md'

    with open(test_cases_file) as f:
        content = f.read()

    url = await conf.create_or_update_page(space_key=space_key, title=page_title, body=content)
    return {'status': 'success', 'page_url': url}


async def run_tests(cfg: dict, suite: str = 'all', test_filter: str = '') -> dict[str, Any]:
    results = {}
    ui_dir  = Path(__file__).parent.parent / 'automation' / 'ui'
    api_dir = Path(__file__).parent.parent / 'automation' / 'api'

    if suite in ('ui', 'all') and ui_dir.exists():
        # Use local playwright executable instead of npx
        playwright_exe = ui_dir / 'node_modules' / '.bin' / 'playwright.cmd'
        if not playwright_exe.exists():
            playwright_exe = ui_dir / 'node_modules' / '.bin' / 'playwright'
        
        cmd = [str(playwright_exe), 'test', '--reporter=json']
        if test_filter:
            cmd += ['--grep', test_filter]
        proc = await asyncio.create_subprocess_exec(
            *cmd, cwd=str(ui_dir),
            stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE,
        )
        stdout, _ = await proc.communicate()
        try:
            report = json.loads(stdout.decode())
            stats = report.get('stats', {})
            results['ui'] = {
                'passed':  stats.get('expected', 0),
                'failed':  stats.get('unexpected', 0),
                'skipped': stats.get('skipped', 0),
                'exit_code': proc.returncode,
            }
        except Exception:
            results['ui'] = {'raw': stdout.decode()[:500], 'exit_code': proc.returncode}

    if suite in ('api', 'all') and api_dir.exists():
        proc = await asyncio.create_subprocess_exec(
            'pytest', 'tests/', '-v', '--json-report', '--json-report-file=/tmp/api_report.json',
            cwd=str(api_dir),
            stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE,
        )
        stdout, _ = await proc.communicate()
        results['api'] = {'output': stdout.decode()[-1000:], 'exit_code': proc.returncode}

    return {'status': 'success', 'results': results}


# ─────────────────── Dispatcher ──────────────────────────────────────────────

async def dispatch(name: str, tool_input: dict, cfg: dict) -> str:
    try:
        if name == 'ingest_requirements':
            r = await ingest_requirements(cfg, **tool_input)
        elif name == 'capture_dom_and_generate_locators':
            r = await capture_dom_and_generate_locators(cfg, **tool_input)
        elif name == 'generate_playwright_tests':
            r = await generate_playwright_tests(cfg, **tool_input)
        elif name == 'generate_api_tests':
            r = await generate_api_tests(cfg, **tool_input)
        elif name == 'push_to_jira':
            r = await push_to_jira(cfg, **tool_input)
        elif name == 'publish_to_confluence':
            r = await publish_to_confluence(cfg, **tool_input)
        elif name == 'run_tests':
            r = await run_tests(cfg, **tool_input)
        else:
            r = {'error': f'Unknown tool: {name}'}
    except Exception as exc:
        r = {'error': str(exc)}
    return json.dumps(r, indent=2)


# ─────────────────── Mode A: Anthropic API (direct) ──────────────────────────

async def run_api_mode(cfg: dict):
    """
    Orchestration via the Anthropic Python SDK.
    Requires ANTHROPIC_API_KEY in the environment.
    Claude is called directly — no claude CLI needed.
    """
    import anthropic

    client = anthropic.Anthropic(api_key=os.environ['ANTHROPIC_API_KEY'])
    app_name = cfg['app']['name']
    tools = build_tools(cfg)

    system = f"""
You are a QA Orchestrator for {app_name}.
Use the available tools to run the complete QA workflow:
1. Ingest requirements and generate test cases
2. Capture DOM from live pages to generate locators
3. Generate Playwright UI test scripts
4. Generate API test scripts (if API schema available)
5. Push test cases to Jira
6. Publish test plan to Confluence
7. Execute tests and report results
Always run DOM capture BEFORE test generation.
"""

    user_msg = f"""
Run the full QA workflow for {app_name}:
- Base URL: {cfg['target']['base_url']}
- Test areas: {', '.join(cfg.get('test_areas', ['Full application'])[:3])}...
- Pages to capture: {len(cfg.get('pages', []))} pages
- API schema available: {'yes' if cfg['requirements'].get('api_schema_sources') else 'no'}

Execute all steps and provide a final summary.
"""

    messages = [{'role': 'user', 'content': user_msg}]

    while True:
        response = client.messages.create(
            model='claude-opus-4-6',
            max_tokens=8192,
            thinking={'type': 'adaptive'},
            system=system,
            tools=tools,
            messages=messages,
        )

        for block in response.content:
            if block.type == 'text':
                print(f'\n[Orchestrator] {block.text}')

        messages.append({'role': 'assistant', 'content': response.content})

        if response.stop_reason == 'end_turn':
            print('\n✅ Workflow complete.')
            break

        if response.stop_reason == 'tool_use':
            tool_results = []
            for block in response.content:
                if block.type == 'tool_use':
                    print(f'\n→ [{block.name}] {json.dumps(block.input)[:120]}')
                    result = await dispatch(block.name, block.input, cfg)
                    print(f'← {result[:200]}')
                    tool_results.append({
                        'type': 'tool_result',
                        'tool_use_id': block.id,
                        'content': result,
                    })
            messages.append({'role': 'user', 'content': tool_results})


# ─────────────────── Mode B: Claude CLI (claude_agent_sdk) ───────────────────

async def run_claude_mode(cfg: dict, config_path: str):
    """
    Orchestration via the Claude CLI (claude_agent_sdk).
    Does NOT call the Anthropic API directly — delegates entirely to the
    local `claude` binary.  Each pipeline step is dispatched via run_step.py
    so Claude can call them as bash commands.
    """
    from claude_agent_sdk import query, ClaudeAgentOptions, ResultMessage

    app_name  = cfg['app']['name']
    step_runner = str(Path(__file__).parent / 'run_step.py')
    abs_config  = str(Path(config_path).resolve())

    steps = [
        ('ingest_requirements',              'Ingest requirements → manual test cases'),
        ('capture_dom_and_generate_locators','Capture live DOM → locators.ts'),
        ('generate_playwright_tests',        'Generate Playwright UI test specs'),
        ('generate_api_tests',               'Generate pytest API test scripts'),
        ('push_to_jira',                     'Push test cases to Jira'),
        ('publish_to_confluence',            'Publish test plan to Confluence'),
        ('run_tests',                        'Execute tests and report results'),
    ]

    steps_list = '\n'.join(
        f'{i+1}. python "{step_runner}" {name} --config "{abs_config}"  # {desc}'
        for i, (name, desc) in enumerate(steps)
    )

    prompt = f"""
You are a QA Orchestrator for {app_name}.
Target: {cfg['target']['base_url']}
Pages to capture: {len(cfg.get('pages', []))}
API schema available: {'yes' if cfg['requirements'].get('api_schema_sources') else 'no'}

Run the full QA workflow by executing each bash command below in order.
After each command, read its JSON output and summarise the result before
moving to the next step. If a step returns an error or "skipped" status,
note it and continue.

Steps:
{steps_list}

Finish with a concise summary table: step | status | key output.
"""

    # Remove any API key loaded from .env so the claude CLI uses its own stored credentials
    os.environ.pop('ANTHROPIC_API_KEY', None)

    # Export the resolved CLI path so nested run_step.py subprocesses inherit it
    if CLAUDE_CLI:
        os.environ['CLAUDE_CLI_PATH'] = CLAUDE_CLI

    print('[claude mode] Handing control to claude CLI …\n', flush=True)

    def _stderr(line: str):
        print(f'[claude stderr] {line}', flush=True)

    got_result = False
    try:
        async for msg in query(prompt=prompt, options=ClaudeAgentOptions(
            allowed_tools=['Bash'],
            permission_mode='acceptEdits',
            max_turns=30,
            cli_path=CLAUDE_CLI,
            stderr=_stderr,
        )):
            if isinstance(msg, ResultMessage):
                got_result = True
                print(f'\n✅ Workflow complete.\n\n{msg.result}')
            else:
                # Stream intermediate messages so the user can see progress
                raw = getattr(msg, 'text', None) or getattr(msg, 'content', None)
                if raw:
                    # content may be a list of blocks — extract plain text
                    if isinstance(raw, list):
                        text = ' '.join(
                            getattr(b, 'text', '') for b in raw
                            if getattr(b, 'text', None)
                        )
                    else:
                        text = str(raw)
                    if text:
                        enc = sys.stdout.encoding or 'utf-8'
                        print(text.encode(enc, errors='replace').decode(enc), flush=True)
    except Exception as exc:
        if got_result:
            # Result was already received — the exception is a benign SDK exit-code artefact
            print(f'[claude mode] (ignored post-result SDK exception: {exc})', flush=True)
        else:
            raise


# ─────────────────── Main ────────────────────────────────────────────────────

async def main(config_path: str, mode: str):
    cfg = load_config(config_path)
    app_name = cfg['app']['name']

    print('=' * 60)
    print(f'Generic QA Orchestrator — {app_name}')
    print(f'Target : {cfg["target"]["base_url"]}')
    print(f'Config : {config_path}')
    print(f'Mode   : {mode}')
    print('=' * 60)

    if mode == 'api':
        await run_api_mode(cfg)
    else:
        await run_claude_mode(cfg, config_path)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Generic QA Orchestrator')
    parser.add_argument('--config', default='config/inventree.config.json',
                        help='Path to app config JSON file')
    parser.add_argument(
        '--mode',
        choices=['api', 'claude'],
        default='claude',
        help=(
            'Orchestration backend:\n'
            '  api    — call Anthropic API directly (needs ANTHROPIC_API_KEY)\n'
            '  claude — delegate to local claude CLI via claude_agent_sdk (default)'
        ),
    )
    args = parser.parse_args()
    asyncio.run(main(args.config, args.mode))
