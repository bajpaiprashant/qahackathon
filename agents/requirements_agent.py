"""
Requirements Agent — fetches InvenTree Parts docs and generates UI test cases.

Uses the Claude Agent SDK with WebFetch tool to read documentation,
then generates a comprehensive test case set.
"""

import os
from typing import Any

from claude_agent_sdk import query, ClaudeAgentOptions, ResultMessage


DOC_URLS = [
    'https://docs.inventree.org/en/stable/part/',
    'https://docs.inventree.org/en/stable/part/part/',
    'https://docs.inventree.org/en/stable/part/parameter/',
    'https://docs.inventree.org/en/stable/part/template/',
    'https://docs.inventree.org/en/stable/part/revision/',
    'https://docs.inventree.org/en/stable/part/category/',
]

AGENT_PROMPT = """
You are a QA engineer specialising in InvenTree, an open-source inventory management system.

Fetch the following documentation pages and analyse their content:
{doc_urls}

Then generate a COMPREHENSIVE set of UI/manual test cases covering ALL of:

1. **Part Creation** (manual entry and import flows)
   - Required fields only
   - All optional fields
   - Boolean attributes: Virtual, Template, Assembly, Component, Trackable, Purchaseable, Salable
   - Active/Inactive states
   - Units of measure configuration

2. **Part Detail View — all tabs**
   - Stock tab
   - BOM (Bill of Materials) tab
   - Allocated tab
   - Build Orders tab
   - Parameters tab
   - Variants tab
   - Revisions tab
   - Attachments tab
   - Related Parts tab
   - Test Templates tab

3. **Part Categories**
   - Hierarchy creation (root → child → grandchild)
   - Filtering parts by category
   - Parametric tables
   - Category-level settings

4. **Part Revisions**
   - Creating a revision
   - Circular reference prevention
   - Unique revision code enforcement
   - Template restrictions (only template parts can have variants)
   - Revision-of-revision prevention

5. **Negative & Boundary Scenarios**
   - Duplicate IPN
   - Empty required fields
   - Inactive part restrictions
   - Name exceeding max length
   - Invalid category reference
   - Unauthenticated access

Format the output as a Markdown file with this structure:

# InvenTree Parts — UI Manual Test Cases

## Summary Table
| TC ID | Area | Summary | Priority |

## Test Cases

### TC-001: [Title]
**Area:** Part Creation
**Priority:** High
**Preconditions:** ...
**Steps:**
1. ...
**Expected Result:** ...
**Pass Criteria:** ...

(Continue for all test cases, minimum 50 test cases)

Write the complete test cases to the output file: {output_file}
"""


async def run(
    doc_urls: list[str] | None = None,
    output_file: str = '../test-cases/ui-manual-tests.md',
) -> dict[str, Any]:
    if doc_urls is None:
        doc_urls = DOC_URLS

    prompt = AGENT_PROMPT.format(
        doc_urls='\n'.join(f'- {u}' for u in doc_urls),
        output_file=output_file,
    )

    result_text = ''
    total_messages = 0

    async for message in query(
        prompt=prompt,
        options=ClaudeAgentOptions(
            allowed_tools=['WebFetch', 'Write'],
            permission_mode='acceptEdits',
            system_prompt='You are a senior QA engineer with deep expertise in web application testing.',
        ),
    ):
        if isinstance(message, ResultMessage):
            result_text = message.result
        total_messages += 1

    return {
        'status': 'success',
        'output_file': output_file,
        'messages_processed': total_messages,
        'summary': result_text[:500] if result_text else 'Completed',
    }


if __name__ == '__main__':
    import asyncio
    asyncio.run(run())
