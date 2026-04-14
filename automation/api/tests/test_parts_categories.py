"""
API Tests — Part Categories CRUD, hierarchy, relational integrity.
"""

import pytest
import requests
import time


def test_create_category(create_category):
    """TC-CAT-001 | POST /api/part/category/ creates a category."""
    cat = create_category(f'Cat_Root_{int(time.time())}')
    assert cat['pk'] is not None
    assert 'name' in cat


def test_create_category_hierarchy(create_category, api_headers, base_url):
    """TC-CAT-002 | Creating child category with parent sets hierarchy."""
    parent = create_category(f'Parent_{int(time.time())}')
    child  = create_category(f'Child_{int(time.time())}', parent=parent['pk'])
    assert child['parent'] == parent['pk']


def test_list_categories(api_headers, base_url):
    """TC-CAT-003 | GET /api/part/category/ returns a paginated list."""
    resp = requests.get(f'{base_url}/api/part/category/', headers=api_headers)
    assert resp.status_code == 200
    data = resp.json()
    assert 'results' in data or isinstance(data, list)


def test_filter_categories_by_parent(create_category, api_headers, base_url):
    """TC-CAT-004 | Filter categories by parent returns only children."""
    parent = create_category(f'FilterParent_{int(time.time())}')
    child1 = create_category(f'FC1_{int(time.time())}', parent=parent['pk'])
    child2 = create_category(f'FC2_{int(time.time())}', parent=parent['pk'])

    resp = requests.get(
        f'{base_url}/api/part/category/',
        params={'parent': parent['pk']},
        headers=api_headers,
    )
    assert resp.status_code == 200
    pks = [c['pk'] for c in resp.json().get('results', resp.json())]
    assert child1['pk'] in pks
    assert child2['pk'] in pks


def test_create_part_in_category(create_part, create_category):
    """TC-CAT-005 | Creating a part with category assigns it correctly."""
    cat = create_category(f'PartCat_{int(time.time())}')
    part = create_part(name=f'InCat_{int(time.time())}', category=cat['pk'])
    assert part['category'] == cat['pk']


def test_delete_category(api_headers, base_url):
    """TC-CAT-006 | DELETE /api/part/category/{pk}/ removes it."""
    resp = requests.post(
        f'{base_url}/api/part/category/',
        json={'name': f'DeleteMe_{int(time.time())}'},
        headers=api_headers,
    )
    assert resp.status_code == 201
    pk = resp.json()['pk']

    del_resp = requests.delete(f'{base_url}/api/part/category/{pk}/', headers=api_headers)
    assert del_resp.status_code in (200, 204)

    get_resp = requests.get(f'{base_url}/api/part/category/{pk}/', headers=api_headers)
    assert get_resp.status_code == 404


def test_category_missing_name_returns_400(api_headers, base_url):
    """TC-CAT-007 | POST category without name returns 400."""
    resp = requests.post(
        f'{base_url}/api/part/category/',
        json={},
        headers=api_headers,
    )
    assert resp.status_code == 400
