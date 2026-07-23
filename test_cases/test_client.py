import pytest
from api_client.client import ApiClient
from utils.config_loader import ConfigLoader

@pytest.mark.webtest
def test_api_client():
    client = ApiClient('https://httpbin.org')
    response = client.get('/get', params={"key": "value"})
    assert response.status_code == 200
    data = response.json()
    print('data',data)
    assert data["args"]["key"] == "value"

@pytest.mark.webtest
def test_config_loader():
    loader = ConfigLoader('data/config.yaml')
    base_url = loader.get('dev.base_url')
    print(base_url)
    assert base_url == "https://httpbin.org"
