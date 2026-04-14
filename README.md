# QAHub AI Hackathon 2026 — Multi-Agent QA Automation Suite

## Overview

AI-powered, multi-agent QA system that works for **any web application**.  
Point it at a URL + requirements docs and it automatically:

1. Ingests requirements (URLs, files, Confluence pages, Jira epics)
2. Captures live DOM and generates a centralized locator registry
3. Generates Playwright TypeScript UI tests + pytest API tests
4. Creates Jira test cases and publishes a Confluence test plan
5. Executes the full suite and reports results

**Stack:** Claude Agent SDK (`claude-opus-4-6`) · Playwright MCP · pytest · Jira · Confluence

---

## Project Structure

```
submission/
├── agents/
│   ├── orchestrator.py          # Multi-agent orchestrator (InvenTree-specific)
│   ├── generic_orchestrator.py  # Config-driven orchestrator (any web app)
│   ├── dom_capture_agent.py     # DOM capture + locator generation agent
│   ├── requirements_agent.py    # Requirements ingestion sub-agent
│   ├── setup_new_app.py         # ← Interactive wizard: configure any new app
│   ├── prompts.md
│   ├── requirements.txt
│   └── config/
│       ├── app_config.schema.json      # JSON schema for app configs
│       ├── inventree.config.json       # InvenTree config
│       └── example_shopify.config.json # Shopify example (shows generality)
├── automation/
│   ├── ui/                      # Playwright TypeScript UI tests
│   │   ├── package.json
│   │   ├── playwright.config.ts
│   │   └── tests/
│   │       ├── helpers/
│   │       │   ├── page-location.ts   # ← URL-based page location detection
│   │       │   ├── locators.ts        # ← Centralized locator registry
│   │       │   ├── jira-reporter.ts
│   │       │   └── inventree-api.ts
│   │       └── parts/
│   │           ├── part-creation.spec.ts
│   │           ├── part-detail.spec.ts
│   │           ├── part-categories.spec.ts
│   │           ├── part-revisions.spec.ts
│   │           └── cross-functional.spec.ts
│   ├── api/                     # pytest API tests
│   │   ├── requirements.txt
│   │   ├── conftest.py
│   │   └── tests/
│   │       ├── test_parts_crud.py       # 15 CRUD + validation tests
│   │       ├── test_parts_categories.py
│   │       └── test_parts_validation.py
│   └── jira-confluence/
│       ├── jira_client.py
│       └── confluence_client.py
└── test-cases/
    ├── ui-manual-tests.md
    └── api-manual-tests.md
```

---

## Quick Start

### Option A — Run against InvenTree (default config)

```bash
# 1. Start InvenTree (Docker)
git clone https://github.com/inventree/InvenTree && cd InvenTree
docker compose up -d
# → http://localhost:8000  (admin / inventree)

# 2. Run the multi-agent orchestrator
cd submission/agents
pip install -r requirements.txt
python generic_orchestrator.py --config config/inventree.config.json

# 3. Run UI tests (Playwright)
cd submission/automation/ui
npm install && npx playwright install chromium
npx playwright test --headed

# 4. Run API tests (pytest)
cd submission/automation/api
pip install -r requirements.txt
pytest tests/ -v
```

> **No Docker?** Use the public demo instead:  
> Set `INVENTREE_BASE_URL=https://demo.inventree.org` in your `.env`

---

### Option B — Automate a completely different web app

```bash
cd submission/agents

# Step 1: generate a config for your app (interactive wizard)
python setup_new_app.py
# → answers a few prompts → writes config/my_app.config.json

# Step 2: run the orchestrator with that config
python generic_orchestrator.py --config config/my_app.config.json
```

The wizard asks for:
- App name, type (SPA / MPA / hybrid), framework
- Base URL, login credentials, post-login URL pattern
- Requirements sources (docs URLs, local files, text, Confluence pages, Jira epics)
- Pages to test (with `{ID}` placeholders for detail pages)
- Test focus areas
- Optional Jira project key + Confluence space key

---

## Architecture — Multi-Agent Flow

```
generic_orchestrator.py  (Claude Opus 4.6, adaptive thinking)
│
├── ingest_requirements        → requirements_agent.py
│     Fetches/parses all docs, returns structured feature list
│
├── capture_dom_and_locators   → dom_capture_agent.py  [Playwright MCP]
│     Navigates each configured page in a real browser
│     Inspects live DOM, generates automation/ui/tests/helpers/locators.ts
│
├── generate_playwright_tests  → Claude (tool call)
│     Writes spec files using PageLocationDetector + locators registry
│
├── generate_api_tests         → Claude (tool call)
│     Writes pytest tests covering CRUD, validation, edge cases
│
├── push_to_jira               → jira_client.py
│     Creates one Jira issue per test case (skipped if keys not set)
│
├── publish_to_confluence      → confluence_client.py
│     Publishes structured test plan page (skipped if keys not set)
│
└── run_tests                  → subprocess (pytest + playwright)
      Streams results back into the orchestrator loop
```

### Page Location Detection

`page-location.ts` identifies exactly where in the app a test is running:

```typescript
import { PageLocation, PageLocationDetector } from '../helpers/page-location';

const loc = await PageLocationDetector.detect(page);
// { type: 'part-detail', id: 42, tab: 'parameters',
//   breadcrumb: 'Part Detail (id=42) › Parameters tab' }

await PageLocationDetector.assertAt(page, { type: 'part-detail', id: 42 });
await PageLocationDetector.waitForLocation(page, { type: 'parts-list' });
```

URL patterns are driven by the app config, making the detector work for any app.

### DOM Capture + Locator Registry

`dom_capture_agent.py` uses Playwright MCP to navigate every configured page, inspect
the live DOM, and write `locators.ts` with priority-ranked selectors:

```typescript
// Priority: data-testid > aria-label > input[name] > stable CSS > :has-text()
export const Locators = {
  partCreate: {
    nameInput: 'input[name="name"], #id_name',
    saveButton: 'button[type="submit"]',
  },
  partDetail: {
    tabParameters: '.nav-link:has-text("Parameters")',
  },
  // ...
};
```

---

## Configuration

### `.env` file

Copy `.env.example` to `.env`:

```env
# Target app
INVENTREE_BASE_URL=http://localhost:8000
INVENTREE_USERNAME=admin
INVENTREE_PASSWORD=inventree

# Claude API (required)
ANTHROPIC_API_KEY=sk-ant-...

# Jira (optional — skip if not configured)
JIRA_BASE_URL=https://your-org.atlassian.net
JIRA_API_TOKEN=<jira-api-token>
JIRA_EMAIL=your@email.com
JIRA_PROJECT_KEY=QA

# Confluence (optional — skip if not configured)
CONFLUENCE_BASE_URL=https://your-org.atlassian.net/wiki
CONFLUENCE_API_TOKEN=<confluence-api-token>
CONFLUENCE_SPACE_KEY=QA
```

Both Jira and Confluence integrations are **gracefully skipped** when tokens are
not set — the rest of the pipeline still runs.

### App config schema

See `agents/config/app_config.schema.json` for the full JSON schema.  
Key fields:

| Field | Description |
|---|---|
| `app.type` | `spa` / `mpa` / `hybrid` |
| `target.base_url` | Root URL of the app |
| `requirements.sources` | Array of `{type, value, label}` — url / file / text / confluence_page / jira_epic |
| `pages` | Pages to visit; use `{ID}` in URL for detail pages |
| `url_patterns` | Regex → page-type mapping for `PageLocationDetector` |
| `test_areas` | Plain-English focus areas for test generation |

---

## IDE Integration

Works with any IDE — no IDE-specific config required:

| IDE | How it works |
|---|---|
| **Cursor** | Open `submission/` as workspace; run `python generic_orchestrator.py` from the terminal agent |
| **GitHub Copilot** | `@workspace` references test files; Copilot Chat can generate additional tests |
| **VS Code** | Playwright Test Explorer picks up `playwright.config.ts`; Python test runner finds `conftest.py` |
| **JetBrains** | pytest runner detects `conftest.py`; Playwright plugin handles UI specs |

---

## Running Tests Independently

```bash
# API tests only
cd submission/automation/api
pytest tests/ -v --tb=short

# UI tests only
cd submission/automation/ui
npx playwright test

# Single spec
npx playwright test tests/parts/part-creation.spec.ts --headed

# With Jira reporter
JIRA_BASE_URL=https://... npx playwright test
```
