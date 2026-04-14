"""
pytest configuration and shared fixtures for InvenTree API tests.
"""

import os
import pytest
import requests
from dotenv import load_dotenv

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '../../..', '.env'))

BASE_URL    = os.getenv('INVENTREE_BASE_URL', 'http://localhost').rstrip('/')
USERNAME    = os.getenv('INVENTREE_USERNAME', 'admin')
PASSWORD    = os.getenv('INVENTREE_PASSWORD', 'password123')


# ─────────────────────────── Auth fixture ────────────────────────────────────

@pytest.fixture(scope='session')
def auth_token():
    """Obtain a session-scoped API token."""
    resp = requests.get(f'{BASE_URL}/api/user/token/', auth=(USERNAME, PASSWORD))
    assert resp.status_code == 200, f'Auth failed: {resp.status_code} {resp.text}'
    return resp.json()['token']


@pytest.fixture(scope='session')
def api_headers(auth_token):
    return {
        'Authorization': f'Token {auth_token}',
        'Content-Type': 'application/json',
    }


@pytest.fixture(scope='session')
def base_url():
    return BASE_URL


# ─────────────────────── Part CRUD helpers ────────────────────────────────────

@pytest.fixture
def create_part(api_headers, base_url):
    """Factory fixture: creates a part, yields its pk, deletes on teardown."""
    created = []

    def _create(**kwargs):
        resp = requests.post(f'{base_url}/api/part/', json=kwargs, headers=api_headers)
        assert resp.status_code == 201, f'Create part failed: {resp.status_code} {resp.text}'
        data = resp.json()
        created.append(data['pk'])
        return data

    yield _create

    for pk in created:
        requests.delete(f'{base_url}/api/part/{pk}/', headers=api_headers)


@pytest.fixture
def create_category(api_headers, base_url):
    """Factory fixture: creates a category, yields it, deletes on teardown."""
    created = []

    def _create(name, parent=None):
        body = {'name': name}
        if parent is not None:
            body['parent'] = parent
        resp = requests.post(f'{base_url}/api/part/category/', json=body, headers=api_headers)
        assert resp.status_code == 201, f'Create category failed: {resp.status_code} {resp.text}'
        data = resp.json()
        created.append(data['pk'])
        return data

    yield _create

    for pk in reversed(created):
        requests.delete(f'{base_url}/api/part/category/{pk}/', headers=api_headers)
