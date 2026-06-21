import allure
import pytest
from api_client.client import ApiClient
from utils.config_loader import config
import utils.assertions as assertions
from utils.runner_util import runner


@allure.feature("Token鉴权流程测试")
class TestTokenFlow:
    # 定义函数级fixture避免session污染
    @pytest.fixture(scope="function")
    def mock_client(self):
        """返回指向Mock服务的客户端"""
        return ApiClient(base_url=config.get("mock_login_server.base_url"))

    @allure.story("登录流程")
    @allure.title("正确账号密码登录，应返回token")
    @pytest.mark.login
    def test_login_success(self, mock_client):
        payload = {
            "username": config.get("mock_login_server.test_account.username"),
            "password": config.get("mock_login_server.test_account.password")
        }
        response = mock_client.post("/api/login", json=payload)
        assert response.status_code == 200
        data = response.json()
        assertions.assert_status_code(response, 200)
        assertions.assert_field_exists(data, "data.token")
        allure.attach(str(data), "登录响应", allure.attachment_type.JSON)

    @allure.story("登录流程")
    @allure.title("错误密码登录，应返回401")
    @pytest.mark.login
    def test_login_fail(self, mock_client):
        payload = {
            "username": config.get("mock_login_server.test_account.username"),
            "password": config.get("mock_login_server.wrong_account.password")
        }
        response = mock_client.post("/api/login", json=payload)
        assertions.assert_status_code(response, 401)
        data = response.json()
        assertions.assert_field_value(data,"code",401)

    @allure.story("业务请求")
    @allure.title("携带有效token请求订单列表，应返回数据")
    @pytest.mark.login
    def test_order_list_with_valid_token(self, valid_with_token):
        order_resp = valid_with_token.get("/api/order/list")
        assertions.assert_status_code(order_resp,200)
        order_data = order_resp.json()
        assertions.assert_field_value(order_data, "code", 200)
        allure.attach(str(order_data), "订单列表响应", allure.attachment_type.JSON)

    @allure.story("业务请求")
    @allure.title("未携带token请求业务接口，应返回401")
    @pytest.mark.login
    def test_order_list_without_token(self, mock_client):
        # 不设置token，直接请求
        print('headers:', mock_client.session.headers)
        response = mock_client.get("/api/order/list")
        assertions.assert_status_code(response,401)
        assertions.assert_business_code(response,401)

    @allure.story("业务请求")
    @allure.title("登录后访问业务接口流程校验,返回比对结果")
    @pytest.mark.login
    def test_login_flow(self, valid_with_token):
        my_var = {}
        results = []
        data = config.get('user_login_flow')
        allure.title(data['name'])
        for step in data['steps']:
            for k, v in step.items():
                print(k, v)
                result=runner(k, v, my_var)
                results.append(result)
        assert False not in results,f"流程校验失败"