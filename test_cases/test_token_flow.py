import allure
import pytest
from api_client.client import ApiClient
from utils.config_loader import config


@allure.feature("Token鉴权流程测试")
class TestTokenFlow:
    # 定义函数级fixture避免session污染
    @pytest.fixture(scope="function")
    def mock_client(self):
        """返回指向Mock服务的客户端"""
        return ApiClient(base_url=config.get("mock_server.base_url"))

    @allure.story("登录流程")
    @allure.title("正确账号密码登录，应返回token")
    @pytest.mark.login
    def test_login_success(self, mock_client):
        payload = {
            "username": config.get("mock_server.test_account.username"),
            "password": config.get("mock_server.test_account.password")
        }
        response = mock_client.post("/api/login", json=payload)
        assert response.status_code == 200
        data = response.json()
        assert data["code"] == 200
        assert data["data"]["token"] is not None
        allure.attach(str(data), "登录响应", allure.attachment_type.JSON)

    @allure.story("登录流程")
    @allure.title("错误密码登录，应返回401")
    @pytest.mark.login
    def test_login_fail(self, mock_client):
        payload = {
            "username": config.get("mock_server.test_account.username"),
            "password": config.get("mock_server.wrong_account.password")
        }
        response = mock_client.post("/api/login", json=payload)
        assert response.status_code == 401
        data = response.json()
        assert data["code"] == 401

    @allure.story("业务请求")
    @allure.title("携带有效token请求订单列表，应返回数据")
    @pytest.mark.login
    def test_order_list_with_valid_token(self, valid_with_token):
        order_resp = valid_with_token.get("/api/order/list")
        assert order_resp.status_code == 200, f"登录失败，状态码: {order_resp.status_code}, 响应: {order_resp.text}"
        order_data = order_resp.json()
        assert order_data["code"] == 200
        assert len(order_data["data"]) > 0
        allure.attach(str(order_data), "订单列表响应", allure.attachment_type.JSON)

    @allure.story("业务请求")
    @allure.title("未携带token请求业务接口，应返回401")
    @pytest.mark.login
    def test_order_list_without_token(self, mock_client):
        # 不设置token，直接请求
        print('headers:', mock_client.session.headers)
        response = mock_client.get("/api/order/list")
        assert response.status_code == 401
        assert response.json()["code"] == 401
