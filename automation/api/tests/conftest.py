import os
import requests
import pytest
from dotenv import load_dotenv

# Load .env file
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '../../../', '.env'))

@pytest.fixture(scope="session")
def base_url():
    return os.getenv("API_BASE_URL", os.getenv("INVENTREE_BASE_URL", "https://demo.inventree.org"))

@pytest.fixture(scope="session")
def api_auth(base_url):
    """Retrieves an API token to use across all API tests."""
    username = os.getenv("TARGET_USERNAME", os.getenv("INVENTREE_USERNAME", "admin"))
    password = os.getenv("TARGET_PASSWORD", os.getenv("INVENTREE_PASSWORD", "password123"))

    # In InvenTree, the auth token is obtained via GET /api/user/token/ with Basic auth
    response = requests.get(f"{base_url}/api/user/token/", auth=(username, password))
    if response.status_code == 200:
        return response.json().get('token')

    # Fallback to session basic auth if token not generated in test env
    return (username, password)

@pytest.fixture(scope="function")
def api_client(base_url, api_auth):
    """Returns a configured requests session."""
    session = requests.Session()
    if isinstance(api_auth, str):
        session.headers.update({"Authorization": f"Token {api_auth}"})
    else:
        session.auth = api_auth
    
    # Store base_url on the session for convenience
    session.base_url = base_url
    return session
