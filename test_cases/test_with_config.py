from api_client.client import ApiClient


def test_config_loading():
    #从配置中获取默认env环境bash_url和time_out
    client = ApiClient.from_config()
    print(client.base_url)
    response = client.get('/get')
    assert response.status_code == 200