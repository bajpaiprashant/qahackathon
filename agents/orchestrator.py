"""
Multi-Agent Orchestrator for InvenTree QA
==========================================

Architecture:
  orchestrator (claude-opus-4-6, adaptive thinking)
    ├── requirements-agent   → fetches InvenTree docs, generates manual test cases
    ├── api-spec-agent       → analyses API schema, generates API test cases
    ├── dom-capture-agent    → navigates live pages via Playwright MCP, captures DOM,
    │                          generates centralized locators.ts registry
    ├── test-writer-agent    → generates/refines Playwright + pytest scripts
    ├── jira-agent           → pushes test cases to Jira
    └── confluence-agent     → publishes test docs to Confluence

The orchestrator uses Claude API tool use to call each sub-agent.
Sub-agents are spawned via the Claude Agent SDK.
"""

import os
import asyncio
import json
from typing import Any

import anthropic
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic(api_key=os.environ['ANTHROPIC_API_KEY'])

# ─────────────────────────── Tool definitions ─────────────────────────────────

TOOLS = [
    {
        'name': 'run_requirements_agent',
        'description': (
            'Fetches InvenTree Parts documentation from docs.inventree.org, '
            'ingests requirements, and generates comprehensive UI manual test cases '
            'covering all specified areas (creation, detail tabs, categories, '
            'attributes, revisions, negative scenarios). '
            'Returns the test cases as structured JSON.'
        ),
        'input_schema': {
            'type': 'object',
            'properties': {
                'doc_urls': {
                    'type': 'array',
                    'items': {'type': 'string'},
                    'description': 'List of documentation URLs to ingest',
                },
                'output_file': {
                    'type': 'string',
                    'description': 'Path to write the generated test cases (markdown)',
                },
            },
            'required': ['doc_urls', 'output_file'],
        },
    },
    {
        'name': 'run_api_spec_agent',
        'description': (
            'Ingests the InvenTree API schema from docs.inventree.org, '
            'generates API manual test cases (CRUD, filtering, validation, '
            'relational integrity, edge cases), and generates pytest automation scripts.'
        ),
        'input_schema': {
            'type': 'object',
            'properties': {
                'api_schema_url': {'type': 'string'},
                'output_file': {'type': 'string'},
            },
            'required': ['api_schema_url', 'output_file'],
        },
    },
    {
        'name': 'run_jira_agent',
        'description': (
            'Creates Jira test issues from the provided test cases. '
            'Each test case becomes a Jira "Test" issue type with labels, '
            'priority, and description. Returns a list of created issue keys.'
        ),
        'input_schema': {
            'type': 'object',
            'properties': {
                'test_cases_file': {'type': 'string'},
                'project_key': {'type': 'string'},
            },
            'required': ['test_cases_file'],
        },
    },
    {
        'name': 'run_confluence_agent',
        'description': (
            'Creates or updates a Confluence page with the test plan, '
            'test cases, and execution summary. '
            'Returns the page URL.'
        ),
        'input_schema': {
            'type': 'object',
            'properties': {
                'title': {'type': 'string'},
                'test_cases_file': {'type': 'string'},
                'space_key': {'type': 'string'},
            },
            'required': ['title', 'test_cases_file'],
        },
    },
    {
        'name': 'run_dom_capture_agent',
        'description': (
            'Launches a browser via Playwright MCP, navigates each InvenTree page '
            '(login, parts list, create part, part detail with all tabs, categories, import), '
            'captures the actual DOM structure, identifies all interactive elements '
            '(inputs, buttons, tabs, tables), and generates a centralized '
            'automation/ui/tests/helpers/locators.ts file with robust Playwright selectors. '
            'Must be run AFTER InvenTree is up and BEFORE test scripts use locators. '
            'Returns path to generated locators file and count of pages captured.'
        ),
        'input_schema': {
            'type': 'object',
            'properties': {
                'base_url': {
                    'type': 'string',
                    'description': 'InvenTree base URL (default: http://localhost:8000)',
                },
                'output_file': {
                    'type': 'string',
                    'description': 'Path to write locators.ts',
                },
            },
            'required': [],
        },
    },
    {
        'name': 'run_playwright_executor',
        'description': (
            'Executes the Playwright UI test suite against a running InvenTree instance. '
            'Returns a JSON report with pass/fail counts and any failures.'
        ),
        'input_schema': {
            'type': 'object',
            'properties': {
                'test_filter': {'type': 'string', 'description': 'Optional grep filter'},
                'headed': {'type': 'boolean', 'default': False},
            },
            'required': [],
        },
    },
]

# ─────────────────────────── Sub-agent implementations ────────────────────────

async def run_requirements_agent(doc_urls: list[str], output_file: str) -> dict[str, Any]:
    """Sub-agent: ingest docs + generate UI manual test cases."""
    import requirements_agent as ra
    return await ra.run(doc_urls=doc_urls, output_file=output_file)


async def run_api_spec_agent(api_schema_url: str, output_file: str) -> dict[str, Any]:
    """Sub-agent: ingest API schema + generate API test cases."""
    # Uses Claude Agent SDK with web fetch tool to read the API schema
    from claude_agent_sdk import query, ClaudeAgentOptions, ResultMessage

    prompt = f"""
You are an expert QA engineer. Fetch the InvenTree API schema from:
  {api_schema_url}

Then generate comprehensive API manual test cases covering:
1. CRUD operations on Parts and Part Categories
2. Filtering, pagination, search on /api/part/
3. Field-level validation (required fields, nullable, read-only)
4. Relational integrity (category assignment, supplier linkage)
5. Edge cases (invalid payloads, unauthorized access, conflict scenarios)

Format as a Markdown table with columns: ID | Method | Endpoint | Scenario | Expected Status | Assertions

Write the output to: {output_file}
"""

    result_text = ''
    async for message in query(
        prompt=prompt,
        options=ClaudeAgentOptions(
            allowed_tools=['WebFetch', 'Write'],
            permission_mode='acceptEdits',
        ),
    ):
        if isinstance(message, ResultMessage):
            result_text = message.result

    return {'status': 'success', 'output_file': output_file, 'summary': result_text[:500]}


async def run_jira_agent(test_cases_file: str, project_key: str = 'QA') -> dict[str, Any]:
    """Sub-agent: push test cases to Jira."""
    import sys
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'jira-confluence'))
    from jira_client import JiraClient

    client_jira = JiraClient()
    if not client_jira.enabled:
        return {'status': 'skipped', 'reason': 'Jira not configured (placeholder credentials)'}

    # Read test cases file
    with open(test_cases_file) as f:
        content = f.read()

    keys = await client_jira.bulk_create_test_cases(content, project_key)
    return {'status': 'success', 'created_issues': keys}


async def run_confluence_agent(
    title: str,
    test_cases_file: str,
    space_key: str = 'QA',
) -> dict[str, Any]:
    """Sub-agent: create/update Confluence test plan page."""
    import sys
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'jira-confluence'))
    from confluence_client import ConfluenceClient

    conf = ConfluenceClient()
    if not conf.enabled:
        return {'status': 'skipped', 'reason': 'Confluence not configured (placeholder credentials)'}

    with open(test_cases_file) as f:
        content = f.read()

    url = await conf.create_or_update_page(space_key=space_key, title=title, body=content)
    return {'status': 'success', 'page_url': url}


async def run_playwright_executor(test_filter: str = '', headed: bool = False) -> dict[str, Any]:
    """Sub-agent: run Playwright tests and return JSON report."""
    import subprocess
    ui_dir = os.path.join(os.path.dirname(__file__), '..', 'automation', 'ui')

    cmd = ['npx', 'playwright', 'test', '--reporter=json']
    if test_filter:
        cmd += ['--grep', test_filter]
    if headed:
        cmd.append('--headed')

    proc = await asyncio.create_subprocess_exec(
        *cmd,
        cwd=ui_dir,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE,
    )
    stdout, stderr = await proc.communicate()

    try:
        report = json.loads(stdout.decode())
    except json.JSONDecodeError:
        report = {'raw': stdout.decode()[:2000]}

    return {
        'status': 'success' if proc.returncode == 0 else 'failed',
        'exit_code': proc.returncode,
        'report': report,
    }


# ─────────────────── Tool dispatcher ─────────────────────────────────────────

async def run_dom_capture_agent(base_url: str = BASE_URL, output_file: str = '') -> dict[str, Any]:
    """Sub-agent: navigate live pages, capture DOM, generate locators.ts."""
    import dom_capture_agent as dca
    return await dca.run(base_url=base_url, output_file=output_file or str(dca.LOCATORS_OUTPUT))


async def dispatch_tool(name: str, tool_input: dict[str, Any]) -> str:
    try:
        if name == 'run_dom_capture_agent':
            result = await run_dom_capture_agent(**tool_input)
        elif name == 'run_requirements_agent':
            result = await run_requirements_agent(**tool_input)
        elif name == 'run_api_spec_agent':
            result = await run_api_spec_agent(**tool_input)
        elif name == 'run_jira_agent':
            result = await run_jira_agent(**tool_input)
        elif name == 'run_confluence_agent':
            result = await run_confluence_agent(**tool_input)
        elif name == 'run_playwright_executor':
            result = await run_playwright_executor(**tool_input)
        else:
            result = {'error': f'Unknown tool: {name}'}
    except Exception as exc:
        result = {'error': str(exc), 'tool': name}

    return json.dumps(result, indent=2)


# ─────────────────────────── Main orchestrator ────────────────────────────────

SYSTEM_PROMPT = """
You are the QA Orchestrator for the InvenTree Parts Module QA Suite.

Your job is to coordinate a team of specialized sub-agents to:
1. Ingest requirements from InvenTree documentation
2. Generate comprehensive UI and API manual test cases
3. Generate automation scripts (Playwright + pytest)
4. Push test cases to Jira
5. Publish test plan to Confluence
6. Execute automated tests and report results

Use the available tools to delegate work to each sub-agent.
Always start with requirements ingestion before generating test cases.
Report your overall progress and findings clearly.
"""

USER_PROMPT = """
Execute the full QA workflow for the InvenTree Parts Module:

1. Run the requirements agent to fetch docs from https://docs.inventree.org/en/stable/part/
   and generate UI manual test cases → write to ../test-cases/ui-manual-tests.md

2. Run the API spec agent to fetch https://docs.inventree.org/en/stable/api/schema/part/
   and generate API manual test cases → write to ../test-cases/api-manual-tests.md

3. Run the DOM capture agent to:
   - Launch a real browser via Playwright MCP
   - Navigate each InvenTree page (login, parts list, create, detail + all tabs, categories)
   - Inspect the actual DOM of each page
   - Generate robust Playwright locators (prefer aria > data-* > name attrs > text)
   - Write to ../automation/ui/tests/helpers/locators.ts
   This step MUST run before test execution so tests use real selectors.

4. Attempt to push UI test cases to Jira (project: QA)

5. Attempt to publish the test plan to Confluence (space: QA, title: "InvenTree Parts QA Test Plan")

6. Run the Playwright test executor (non-headed) and report the results

Provide a final summary with: total test cases generated, pages DOM-captured,
locators generated, Jira issues created (or skip reason),
Confluence page URL (or skip reason), and Playwright pass/fail counts.
"""


async def main():
    print('=' * 60)
    print('InvenTree QA Multi-Agent Orchestrator')
    print('Model: claude-opus-4-6 (adaptive thinking)')
    print('=' * 60)

    messages = [{'role': 'user', 'content': USER_PROMPT}]

    while True:
        print('\n[Orchestrator] Calling Claude...')
        response = client.messages.create(
            model='claude-opus-4-6',
            max_tokens=8192,
            thinking={'type': 'adaptive'},
            system=SYSTEM_PROMPT,
            tools=TOOLS,
            messages=messages,
        )

        # Show thinking if present
        for block in response.content:
            if block.type == 'thinking':
                print(f'\n[Thinking] {block.thinking[:300]}...')

        # Show text
        for block in response.content:
            if block.type == 'text':
                print(f'\n[Orchestrator] {block.text}')

        messages.append({'role': 'assistant', 'content': response.content})

        # Done?
        if response.stop_reason == 'end_turn':
            print('\n[Orchestrator] Workflow complete.')
            break

        # Execute tool calls
        if response.stop_reason == 'tool_use':
            tool_results = []
            for block in response.content:
                if block.type == 'tool_use':
                    print(f'\n[Tool Call] {block.name}({json.dumps(block.input)[:200]})')
                    result_str = await dispatch_tool(block.name, block.input)
                    print(f'[Tool Result] {result_str[:300]}...')
                    tool_results.append({
                        'type': 'tool_result',
                        'tool_use_id': block.id,
                        'content': result_str,
                    })

            messages.append({'role': 'user', 'content': tool_results})


if __name__ == '__main__':
    asyncio.run(main())
