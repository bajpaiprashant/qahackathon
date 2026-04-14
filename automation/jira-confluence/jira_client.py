"""
Jira REST API Client
====================
Pushes InvenTree test cases to Jira.

Placeholder credentials:
  JIRA_BASE_URL     = https://your-org.atlassian.net
  JIRA_EMAIL        = your@email.com
  JIRA_API_TOKEN    = <jira-api-token>
  JIRA_PROJECT_KEY  = QA

When these are real values, the client is fully functional.
"""

import os
import base64
import json
import re
from typing import Any

import requests
from dotenv import load_dotenv

load_dotenv()


class JiraClient:
    def __init__(self):
        self.base_url    = os.getenv('JIRA_BASE_URL', 'https://your-org.atlassian.net').rstrip('/')
        self.email       = os.getenv('JIRA_EMAIL', 'your@email.com')
        self.token       = os.getenv('JIRA_API_TOKEN', '<jira-api-token>')
        self.project_key = os.getenv('JIRA_PROJECT_KEY', 'QA')

        self.enabled = (
            'your-org' not in self.base_url and
            '<' not in self.token and
            'your-' not in self.token
        )

    @property
    def _auth_header(self) -> str:
        creds = base64.b64encode(f'{self.email}:{self.token}'.encode()).decode()
        return f'Basic {creds}'

    @property
    def _headers(self) -> dict:
        return {
            'Authorization': self._auth_header,
            'Content-Type': 'application/json',
            'Accept': 'application/json',
        }

    def create_issue(self, summary: str, description: str, issue_type: str = 'Test',
                     priority: str = 'Medium', labels: list[str] | None = None) -> dict[str, Any]:
        """Create a single Jira issue. Returns issue data or raises on error."""
        if not self.enabled:
            print(f'[JiraClient] Skipped (placeholder credentials): {summary}')
            return {'key': 'PLACEHOLDER-000', 'skipped': True}

        payload = {
            'fields': {
                'project': {'key': self.project_key},
                'summary': summary,
                'description': {
                    'type': 'doc', 'version': 1,
                    'content': [{'type': 'paragraph', 'content': [{'type': 'text', 'text': description}]}],
                },
                'issuetype': {'name': issue_type},
                'priority': {'name': priority},
                'labels': labels or ['automation', 'inventree-parts'],
            }
        }

        resp = requests.post(f'{self.base_url}/rest/api/3/issue', json=payload, headers=self._headers)
        resp.raise_for_status()
        return resp.json()

    async def bulk_create_test_cases(self, markdown_content: str, project_key: str = 'QA') -> list[str]:
        """Parse markdown test cases and create Jira issues for each."""
        if not self.enabled:
            print('[JiraClient] Bulk create skipped (placeholder credentials)')
            return []

        # Extract test case blocks from markdown
        pattern = r'### (TC-\d+[^#\n]*)\n(.*?)(?=### TC-|\Z)'
        matches = re.findall(pattern, markdown_content, re.DOTALL)

        created_keys: list[str] = []
        for title, body in matches[:20]:  # cap at 20 to avoid rate limits
            summary = f'[InvenTree Parts] {title.strip()}'
            desc = body.strip()[:1000]

            # Determine priority from keywords
            priority = 'High' if any(w in title.lower() for w in ['critical', 'required', 'auth']) else 'Medium'

            try:
                issue = self.create_issue(
                    summary=summary,
                    description=desc,
                    priority=priority,
                )
                key = issue.get('key', 'UNKNOWN')
                created_keys.append(key)
                print(f'[JiraClient] Created {key}: {summary[:60]}')
            except Exception as exc:
                print(f'[JiraClient] Failed to create issue: {exc}')

        return created_keys

    def create_test_execution(self, summary: str, issue_keys: list[str]) -> dict[str, Any]:
        """Create a test execution issue linking to test cases."""
        description = f'Test Execution for InvenTree Parts module.\nTest cases: {", ".join(issue_keys)}'
        return self.create_issue(summary, description, issue_type='Task', labels=['test-execution'])

    def get_project_info(self) -> dict[str, Any] | None:
        """Verify connectivity and return project info."""
        if not self.enabled:
            return None
        resp = requests.get(
            f'{self.base_url}/rest/api/3/project/{self.project_key}',
            headers=self._headers,
        )
        if resp.ok:
            return resp.json()
        return None
