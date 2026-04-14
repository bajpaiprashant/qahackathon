"""
API Tests — Parts CRUD, field validation, boundary & negative scenarios.
Phase 2 of the hackathon problem statement.
"""

import pytest
import requests
import time


# ════════════════════════════════════════════════════════════════════════════
# TC-API-001: Create Part — minimum payload
# ════════════════════════════════════════════════════════════════════════════

def test_create_part_minimum_payload(create_part):
    """TC-API-001 | POST /api/part/ with only `name` returns 201."""
    part = create_part(name=f'API_Min_{int(time.time())}')
    assert part['pk'] is not None
    assert part['name'].startswith('API_Min_')


# ════════════════════════════════════════════════════════════════════════════
# TC-API-002: Create Part — full payload
# ════════════════════════════════════════════════════════════════════════════

def test_create_part_full_payload(create_part):
    """TC-API-002 | POST /api/part/ with all common fields returns 201."""
    ts = int(time.time())
    part = create_part(
        name=f'API_Full_{ts}',
        description='Full payload test',
        IPN=f'IPN-API-{ts}',
        assembly=True,
        component=True,
        trackable=True,
        purchaseable=True,
        salable=True,
        active=True,
    )
    assert part['assembly'] is True
    assert part['component'] is True
    assert part['purchaseable'] is True
    assert part['active'] is True


# ════════════════════════════════════════════════════════════════════════════
# TC-API-003: Read Part
# ════════════════════════════════════════════════════════════════════════════

def test_read_part(create_part, api_headers, base_url):
    """TC-API-003 | GET /api/part/{pk}/ returns correct part data."""
    part = create_part(name=f'API_Read_{int(time.time())}')
    pk = part['pk']

    resp = requests.get(f'{base_url}/api/part/{pk}/', headers=api_headers)
    assert resp.status_code == 200
    data = resp.json()
    assert data['pk'] == pk
    assert data['name'] == part['name']


# ════════════════════════════════════════════════════════════════════════════
# TC-API-004: Update Part
# ════════════════════════════════════════════════════════════════════════════

def test_update_part_patch(create_part, api_headers, base_url):
    """TC-API-004 | PATCH /api/part/{pk}/ updates fields correctly."""
    part = create_part(name=f'API_Patch_{int(time.time())}')
    pk = part['pk']
    new_desc = 'Updated by PATCH'

    resp = requests.patch(
        f'{base_url}/api/part/{pk}/',
        json={'description': new_desc},
        headers=api_headers,
    )
    assert resp.status_code == 200
    assert resp.json()['description'] == new_desc


# ════════════════════════════════════════════════════════════════════════════
# TC-API-005: Delete Part
# ════════════════════════════════════════════════════════════════════════════

def test_delete_part(api_headers, base_url):
    """TC-API-005 | DELETE /api/part/{pk}/ returns 204 and part is gone."""
    # Create part directly (not via fixture — we want to own deletion)
    resp = requests.post(
        f'{base_url}/api/part/',
        json={'name': f'API_Delete_{int(time.time())}'},
        headers=api_headers,
    )
    assert resp.status_code == 201
    pk = resp.json()['pk']

    del_resp = requests.delete(f'{base_url}/api/part/{pk}/', headers=api_headers)
    assert del_resp.status_code in (200, 204)

    # Verify gone
    get_resp = requests.get(f'{base_url}/api/part/{pk}/', headers=api_headers)
    assert get_resp.status_code == 404


# ════════════════════════════════════════════════════════════════════════════
# TC-API-006: List Parts — pagination
# ════════════════════════════════════════════════════════════════════════════

def test_list_parts_pagination(api_headers, base_url):
    """TC-API-006 | GET /api/part/?limit=5&offset=0 returns max 5 results."""
    resp = requests.get(
        f'{base_url}/api/part/',
        params={'limit': 5, 'offset': 0},
        headers=api_headers,
    )
    assert resp.status_code == 200
    data = resp.json()
    assert 'count' in data
    assert 'results' in data
    assert len(data['results']) <= 5


# ════════════════════════════════════════════════════════════════════════════
# TC-API-007: List Parts — search
# ════════════════════════════════════════════════════════════════════════════

def test_list_parts_search(create_part, api_headers, base_url):
    """TC-API-007 | GET /api/part/?search=<name> finds the part."""
    unique = f'UniqueSearch_{int(time.time())}'
    create_part(name=unique)

    resp = requests.get(
        f'{base_url}/api/part/',
        params={'search': unique},
        headers=api_headers,
    )
    assert resp.status_code == 200
    results = resp.json().get('results', [])
    assert any(p['name'] == unique for p in results), 'Part not found in search results'


# ════════════════════════════════════════════════════════════════════════════
# TC-API-008: List Parts — filter by active
# ════════════════════════════════════════════════════════════════════════════

@pytest.mark.parametrize('active_val', [True, False])
def test_list_parts_filter_active(create_part, api_headers, base_url, active_val):
    """TC-API-008 | active filter returns only matching parts."""
    create_part(name=f'ActiveFilter_{active_val}_{int(time.time())}', active=active_val)

    resp = requests.get(
        f'{base_url}/api/part/',
        params={'active': str(active_val).lower()},
        headers=api_headers,
    )
    assert resp.status_code == 200
    results = resp.json().get('results', [])
    # All returned parts should match the active filter
    for p in results:
        assert p.get('active') == active_val


# ════════════════════════════════════════════════════════════════════════════
# TC-API-009: Missing required field
# ════════════════════════════════════════════════════════════════════════════

def test_create_part_missing_name_returns_400(api_headers, base_url):
    """TC-API-009 | POST /api/part/ without name returns 400."""
    resp = requests.post(
        f'{base_url}/api/part/',
        json={'description': 'No name provided'},
        headers=api_headers,
    )
    assert resp.status_code == 400
    assert 'name' in resp.json()


# ════════════════════════════════════════════════════════════════════════════
# TC-API-010: Duplicate IPN
# ════════════════════════════════════════════════════════════════════════════

def test_duplicate_ipn_returns_400(create_part, api_headers, base_url):
    """TC-API-010 | Duplicate IPN returns 400 validation error."""
    shared_ipn = f'IPN-DUP-{int(time.time())}'
    create_part(name=f'DupIPN_A_{int(time.time())}', IPN=shared_ipn)

    resp = requests.post(
        f'{base_url}/api/part/',
        json={'name': f'DupIPN_B_{int(time.time())}', 'IPN': shared_ipn},
        headers=api_headers,
    )
    assert resp.status_code == 400, f'Expected 400, got {resp.status_code}: {resp.text}'


# ════════════════════════════════════════════════════════════════════════════
# TC-API-011: Unauthenticated access
# ════════════════════════════════════════════════════════════════════════════

def test_unauthenticated_access_returns_401(base_url):
    """TC-API-011 | GET /api/part/ without auth returns 401 or 403."""
    resp = requests.get(f'{base_url}/api/part/')
    assert resp.status_code in (401, 403)


# ════════════════════════════════════════════════════════════════════════════
# TC-API-012: Read non-existent part
# ════════════════════════════════════════════════════════════════════════════

def test_read_nonexistent_part_returns_404(api_headers, base_url):
    """TC-API-012 | GET /api/part/999999999/ returns 404."""
    resp = requests.get(f'{base_url}/api/part/999999999/', headers=api_headers)
    assert resp.status_code == 404


# ════════════════════════════════════════════════════════════════════════════
# TC-API-013: Response schema validation
# ════════════════════════════════════════════════════════════════════════════

REQUIRED_PART_FIELDS = {
    'pk', 'name', 'description', 'IPN', 'active', 'assembly',
    'component', 'trackable', 'purchaseable', 'salable', 'virtual',
    'is_template', 'category', 'thumbnail',
}

def test_part_response_schema(create_part, api_headers, base_url):
    """TC-API-013 | Part detail response contains all required fields."""
    part = create_part(name=f'Schema_{int(time.time())}')
    resp = requests.get(f'{base_url}/api/part/{part["pk"]}/', headers=api_headers)
    assert resp.status_code == 200
    data = resp.json()
    missing = REQUIRED_PART_FIELDS - set(data.keys())
    assert not missing, f'Missing fields in part response: {missing}'


# ════════════════════════════════════════════════════════════════════════════
# TC-API-014: Virtual part flag
# ════════════════════════════════════════════════════════════════════════════

def test_virtual_part_flag_persists(create_part, api_headers, base_url):
    """TC-API-014 | virtual=True is persisted and returned correctly."""
    part = create_part(name=f'Virtual_{int(time.time())}', virtual=True)
    resp = requests.get(f'{base_url}/api/part/{part["pk"]}/', headers=api_headers)
    assert resp.json()['virtual'] is True


# ════════════════════════════════════════════════════════════════════════════
# TC-API-015: Deactivate part (PATCH active=False)
# ════════════════════════════════════════════════════════════════════════════

def test_deactivate_part(create_part, api_headers, base_url):
    """TC-API-015 | PATCH active=False deactivates the part."""
    part = create_part(name=f'Deact_{int(time.time())}', active=True)
    pk = part['pk']

    resp = requests.patch(
        f'{base_url}/api/part/{pk}/',
        json={'active': False},
        headers=api_headers,
    )
    assert resp.status_code == 200
    assert resp.json()['active'] is False
