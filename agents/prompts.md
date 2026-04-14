# Agent Prompts — InvenTree Parts QA Suite

## Orchestrator System Prompt
```
You are the QA Orchestrator for the InvenTree Parts Module QA Suite.
Coordinate specialized sub-agents to:
1. Ingest requirements from InvenTree documentation
2. Generate comprehensive UI and API manual test cases
3. Generate automation scripts (Playwright + pytest)
4. Push test cases to Jira
5. Publish test plan to Confluence
6. Execute automated tests and report results
```

## Requirements Agent Prompt
Fetch the following documentation pages and analyse their content:
- https://docs.inventree.org/en/stable/part/
- https://docs.inventree.org/en/stable/part/part/
- https://docs.inventree.org/en/stable/part/parameter/
- https://docs.inventree.org/en/stable/part/template/
- https://docs.inventree.org/en/stable/part/revision/

Generate a COMPREHENSIVE set of UI/manual test cases covering:
- Part Creation (manual entry and import flows)
- Part Detail View — all tabs
- Part Categories — hierarchy, filtering, parametric tables
- Part Attributes — Virtual, Template, Assembly, Component, Trackable, etc.
- Part Revisions — constraints, circular refs, unique codes
- Negative and boundary scenarios

## API Spec Agent Prompt
Fetch: https://docs.inventree.org/en/stable/api/schema/part/

Generate API test cases covering:
- CRUD on Parts and Part Categories
- Filtering, pagination, search
- Field-level validation
- Relational integrity
- Edge cases (invalid payloads, unauthorized, conflicts)

## DOM Capture Agent (key concept)

`agents/dom_capture_agent.py` uses **Claude Agent SDK + Playwright MCP** to:

1. Launch a real Chromium browser (via `npx @playwright/mcp@latest`)
2. Log in to the live InvenTree instance
3. Navigate each page: login, parts list, create form, part detail (all tabs), categories, import
4. Inspect the actual DOM — find inputs by `name`, `id`, `aria-label`, `data-*`
5. Generate `automation/ui/tests/helpers/locators.ts` with verified, ranked selectors

Locator priority during capture:
```
data-testid / data-*  >  aria-label / role  >  input[name]  >  CSS class (stable)  >  :has-text()
```

All Playwright tests import from `locators.ts`:
```typescript
import { Locators, TAB_SELECTORS, BOOL_FIELD_SELECTORS } from '../helpers/locators';
await page.fill(Locators.partCreate.nameInput, 'My Part');
await page.click(Locators.partDetail.tabParameters);
```

Run to refresh after InvenTree UI changes:
```bash
cd submission/agents && python dom_capture_agent.py
```

## Page Location Detection (key concept)
The `PageLocationDetector` utility in `automation/ui/tests/helpers/page-location.ts`
identifies WHERE in the InvenTree app the test currently is by:
1. Parsing the current URL pathname
2. Matching against URL pattern registry (e.g. `/part/{id}/` → `part-detail`)
3. Extracting the numeric ID from the URL
4. Detecting the active tab from `?display=` query param or DOM
5. Returning a structured `PageLocation` object with breadcrumb

Usage:
```typescript
const loc = await PageLocation.detect(page);
// { type: 'part-detail', id: 42, tab: 'parameters', breadcrumb: 'Part Detail (id=42) › Parameters tab' }

await PageLocation.assertAt(page, { type: 'part-detail', id: 42 });
await PageLocation.waitForLocation(page, { type: 'part-create' }, 10_000);
```
