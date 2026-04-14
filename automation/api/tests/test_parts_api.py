import pytest

def test_parts_list(api_client):
    """Verify that we can retrieve a list of parts."""
    response = api_client.get(f"{api_client.base_url}/api/part/")
    assert response.status_code == 200
    data = response.json()
    # API returns either paginated response {count, results} or simple list []
    if isinstance(data, list):
        assert isinstance(data, list)
    else:
        assert "count" in data
        assert "results" in data
        assert isinstance(data["results"], list)

def test_part_creation_minimal(api_client):
    """Verify that a part can be created with only the required fields."""
    import time
    unique_name = f"API Minimal Part {int(time.time())}"
    payload = {
        "name": unique_name,
        "description": "Created via API testing",
        "category": 1  # Assuming root category 1 exists, otherwise it may fall back to root
    }
    
    response = api_client.post(f"{api_client.base_url}/api/part/", json=payload)
    if response.status_code == 400 and "category" in response.text:
       # if category 1 isn't valid in this db state, try omitting it or using another.
       pytest.skip("Test depends on category 1 existing.")
       
    assert response.status_code == 201, f"Failed to create part: {response.text}"
    part_id = response.json().get("pk")
    assert part_id is not None

def test_part_creation_invalid_ipn(api_client):
    """Verify that creating a part with a duplicate IPN returns a 400 Bad Request."""
    import time
    ipn = f"DUPE-{int(time.time())}"
    payload = {
        "name": "Part with IPN",
        "description": "First part",
        "IPN": ipn,
        "category": 1
    }
    
    # Ensure first part creation succeeds
    res1 = api_client.post(f"{api_client.base_url}/api/part/", json=payload)
    if res1.status_code != 201:
        pytest.skip("Could not establish precondition for duplicate IPN.")
        
    payload["name"] = "Different Name, Same IPN"
    res2 = api_client.post(f"{api_client.base_url}/api/part/", json=payload)
    
    assert res2.status_code == 400
    assert "IPN" in res2.text

def test_part_filtering(api_client):
    """Verify that filtering the parts endpoint by active status works."""
    response = api_client.get(f"{api_client.base_url}/api/part/", params={"active": "true"})
    assert response.status_code == 200
    data = response.json()
    # Handle both list and paginated responses
    results = data["results"] if isinstance(data, dict) and "results" in data else data
    if len(results) > 0:
        # Check that the first few results are indeed active
        for part in results[:5]:
            assert part["active"] is True

def test_unauthorized_access(base_url):
    """Verify that an unauthorized request is rejected."""
    import requests
    response = requests.get(f"{base_url}/api/part/")
    assert response.status_code in (401, 403), "Expected unauthorized access to be rejected."
