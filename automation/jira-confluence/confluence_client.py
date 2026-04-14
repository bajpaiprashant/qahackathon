"""
Confluence REST API Client
===========================
Publishes InvenTree test plan and test cases to Confluence.

Placeholder credentials:
  CONFLUENCE_BASE_URL  = https://your-org.atlassian.net/wiki
  CONFLUENCE_EMAIL     = your@email.com
  CONFLUENCE_API_TOKEN = <confluence-api-token>
  CONFLUENCE_SPACE_KEY = QA
"""

import os
import base64
import re

import requests
from dotenv import load_dotenv

load_dotenv()


class ConfluenceClient:
    def __init__(self):
        self.base_url  = os.getenv('CONFLUENCE_BASE_URL', 'https://your-org.atlassian.net/wiki').rstrip('/')
        self.email     = os.getenv('CONFLUENCE_EMAIL', 'your@email.com')
        self.token     = os.getenv('CONFLUENCE_API_TOKEN', '<confluence-api-token>')
        self.space_key = os.getenv('CONFLUENCE_SPACE_KEY', 'QA')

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

    def _markdown_to_storage(self, markdown: str) -> str:
        """Convert basic Markdown to Confluence storage format (XHTML)."""
        html = markdown
        # Headers
        html = re.sub(r'^#### (.+)$', r'<h4>\1</h4>', html, flags=re.MULTILINE)
        html = re.sub(r'^### (.+)$', r'<h3>\1</h3>', html, flags=re.MULTILINE)
        html = re.sub(r'^## (.+)$', r'<h2>\1</h2>', html, flags=re.MULTILINE)
        html = re.sub(r'^# (.+)$', r'<h1>\1</h1>', html, flags=re.MULTILINE)
        # Bold
        html = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', html)
        # Code
        html = re.sub(r'`([^`]+)`', r'<code>\1</code>', html)
        # Paragraphs
        lines = html.split('\n')
        result = []
        for line in lines:
            stripped = line.strip()
            if stripped and not stripped.startswith('<h'):
                result.append(f'<p>{stripped}</p>')
            else:
                result.append(line)
        return '\n'.join(result)

    def _find_page(self, space_key: str, title: str) -> dict | None:
        resp = requests.get(
            f'{self.base_url}/rest/api/content',
            params={'spaceKey': space_key, 'title': title, 'expand': 'version'},
            headers=self._headers,
        )
        if resp.ok:
            results = resp.json().get('results', [])
            return results[0] if results else None
        return None

    async def create_or_update_page(
        self,
        title: str,
        body: str,
        space_key: str | None = None,
        parent_title: str | None = None,
    ) -> str:
        """Create or update a Confluence page. Returns page URL."""
        if not self.enabled:
            print(f'[ConfluenceClient] Skipped (placeholder credentials): {title}')
            return 'https://placeholder-confluence-url/wiki'

        space = space_key or self.space_key
        storage_body = self._markdown_to_storage(body)

        existing = self._find_page(space, title)

        if existing:
            # Update
            current_version = existing['version']['number']
            payload = {
                'version': {'number': current_version + 1},
                'title': title,
                'type': 'page',
                'body': {
                    'storage': {'value': storage_body, 'representation': 'storage'}
                },
            }
            resp = requests.put(
                f'{self.base_url}/rest/api/content/{existing["id"]}',
                json=payload,
                headers=self._headers,
            )
        else:
            # Create
            payload: dict = {
                'type': 'page',
                'title': title,
                'space': {'key': space},
                'body': {
                    'storage': {'value': storage_body, 'representation': 'storage'}
                },
            }

            if parent_title:
                parent = self._find_page(space, parent_title)
                if parent:
                    payload['ancestors'] = [{'id': parent['id']}]

            resp = requests.post(
                f'{self.base_url}/rest/api/content',
                json=payload,
                headers=self._headers,
            )

        if resp.ok:
            page_id = resp.json().get('id', 'unknown')
            url = f'{self.base_url}/wiki/spaces/{space}/pages/{page_id}'
            print(f'[ConfluenceClient] Page published: {url}')
            return url
        else:
            print(f'[ConfluenceClient] Failed: {resp.status_code} {resp.text[:200]}')
            return 'error'

    async def create_test_plan_page(self, test_cases_file: str) -> str:
        """Convenience method: read file and create test plan page."""
        with open(test_cases_file) as f:
            content = f.read()

        return await self.create_or_update_page(
            title='InvenTree Parts QA Test Plan',
            body=content,
            parent_title='QA Home',
        )
