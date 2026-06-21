import pytest

from api_client.client import ApiClient
from utils.logger import test_logger as logger
from utils.config_loader import config


@pytest.fixture(scope="session")
def api_client():
    """
    会话级别的 api 客户端（整个测试过程只创建一次）
    """
    logger.info("=== 创建全局 ApiClient ===")
    client = ApiClient(base_url=config.base_url, time_out=config.time_out)
    yield client
    logger.info("=== 关闭全局 ApiClient ===")


@pytest.fixture(scope="function")
def logged_in_client(api_client):
    """
    如果需要登录 token，可以在这里模拟登录并设置 header
    示例：调用登录接口拿到 token，然后 api_client.set_auth_token(token)
    """
    # 模拟登录（实际请替换为真实接口）
    # response = api_client.post("/login", json={"user": "admin", "pwd": "123"})
    # token = response.json()["token"]
    # api_client.set_auth_token(token)
    logger.info("执行登录前置操作")
    yield api_client
    logger.info("登出清理（如有必要）")

    # session级别夹具 请求一次login获取token


@pytest.fixture(scope="session")
def get_token():
    client = ApiClient(base_url=config.get("mock_login_server.base_url"))
    token_param = {"username": config.get("mock_login_server.test_account.username"),
                   "password": config.get("mock_login_server.test_account.password")}
    resp = client.post('/api/login', json=token_param)
    # 先断言状态码，确保响应可用
    assert resp.status_code == 200, f"登录失败，状态码: {resp.status_code}, 响应: {resp.text}"
    token = resp.json()['data']['token']
    return token


# TODO token过期自动刷新

@pytest.fixture(scope="function")
def valid_with_token(get_token):
    client = ApiClient(base_url=config.get("mock_login_server.base_url"))
    client.set_auth_token(get_token)
    yield client
