#!/usr/bin/env python3
"""
CLI runner for individual orchestrator pipeline steps.

Used by the claude_agent_sdk orchestrator so Claude can call each step
via bash without touching the Anthropic API directly.

Usage:
  python run_step.py ingest_requirements --config inventree.config.json
  python run_step.py capture_dom_and_generate_locators --config inventree.config.json
  python run_step.py generate_playwright_tests --config inventree.config.json
  python run_step.py generate_api_tests --config inventree.config.json
  python run_step.py push_to_jira --config inventree.config.json
  python run_step.py publish_to_confluence --config inventree.config.json
  python run_step.py run_tests --config inventree.config.json [--suite ui|api|all] [--filter grep]
"""

import asyncio
import argparse
import json
import os
import sys
from pathlib import Path

# Add agents dir to path so we can import from generic_orchestrator
sys.path.insert(0, str(Path(__file__).parent))

# load_dotenv() in generic_orchestrator may set ANTHROPIC_API_KEY from .env.
# When running in claude mode the sub-agents use the claude CLI, which relies
# on its own stored credentials (~/.claude).  An invalid/placeholder key from
# .env would override those credentials and cause 401 errors, so we remove it.
os.environ.pop('ANTHROPIC_API_KEY', None)

# Ensure CLAUDE_CLI_PATH is set before importing generic_orchestrator so
# _find_claude_exe() picks up the logged-in binary (not the bundled one).
# If the parent already exported it, keep it; otherwise resolve it here.
if not os.environ.get('CLAUDE_CLI_PATH'):
    import shutil as _shutil
    from pathlib import Path as _Path
    _found = _shutil.which('claude')
    if not _found:
        _cc_dir = _Path(os.environ.get('APPDATA', '')) / 'Claude' / 'claude-code'
        if _cc_dir.exists():
            for _v in sorted(_cc_dir.iterdir(), reverse=True):
                _exe = _v / 'claude.exe'
                if _exe.is_file():
                    _found = str(_exe)
                    break
    if not _found:
        _alt = _Path(os.environ.get('LOCALAPPDATA', '')) / 'Programs' / 'claude' / 'claude.exe'
        if _alt.is_file():
            _found = str(_alt)
    if _found:
        os.environ['CLAUDE_CLI_PATH'] = _found

from generic_orchestrator import (
    load_config,
    ingest_requirements,
    capture_dom_and_generate_locators,
    generate_playwright_tests,
    generate_api_tests,
    push_to_jira,
    publish_to_confluence,
    run_tests,
)


STEPS = {
    'ingest_requirements',
    'capture_dom_and_generate_locators',
    'generate_playwright_tests',
    'generate_api_tests',
    'push_to_jira',
    'publish_to_confluence',
    'run_tests',
}


async def main():
    parser = argparse.ArgumentParser(description='Run a single orchestrator step')
    parser.add_argument('step', choices=sorted(STEPS), help='Pipeline step to run')
    parser.add_argument('--config', required=True, help='Path to app config JSON')
    parser.add_argument('--output-file', default='', help='Override output file path')
    parser.add_argument('--output-dir', default='', help='Override output directory')
    parser.add_argument('--suite', default='all', choices=['ui', 'api', 'all'],
                        help='Test suite (for run_tests step)')
    parser.add_argument('--filter', default='', dest='test_filter',
                        help='Grep filter (for run_tests step)')
    args = parser.parse_args()

    cfg = load_config(args.config)
    app_name = cfg['app']['name']
    print(f'[run_step] {args.step} — {app_name}', flush=True)

    step = args.step
    try:
        if step == 'ingest_requirements':
            result = await ingest_requirements(cfg, output_file=args.output_file)

        elif step == 'capture_dom_and_generate_locators':
            result = await capture_dom_and_generate_locators(cfg, output_file=args.output_file)

        elif step == 'generate_playwright_tests':
            result = await generate_playwright_tests(cfg, output_dir=args.output_dir)

        elif step == 'generate_api_tests':
            result = await generate_api_tests(cfg, output_dir=args.output_dir)

        elif step == 'push_to_jira':
            result = await push_to_jira(cfg, test_cases_file=args.output_file)

        elif step == 'publish_to_confluence':
            result = await publish_to_confluence(cfg, test_cases_file=args.output_file)

        elif step == 'run_tests':
            result = await run_tests(cfg, suite=args.suite, test_filter=args.test_filter)

        else:
            result = {'error': f'Unknown step: {step}'}

    except Exception as exc:
        result = {'error': str(exc)}
        print(f'[run_step] ERROR: {exc}', file=sys.stderr, flush=True)
        sys.exit(1)

    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    asyncio.run(main())
