import pytest
import allure

@allure.feature("业务接口测试")
class TestWithConftest:
    @pytest.mark.webtest
    @allure.story("GET 请求")
    @allure.title("测试 GET 方法返回参数一致")
    def test_get_with_fixture(self, api_client):
        """直接使用 conftest 里的 api_client"""
        response = api_client.get("/get", params={"name": "fixture"})
        assert response.status_code == 200
        assert response.json()["args"]["name"] == "fixture"

    @pytest.mark.webtest
    @allure.story("登录")
    @allure.title("登录模拟测试")
    def test_login_mock(self, logged_in_client):
        """使用已登录的客户端"""
        # 这里只是演示，实际需要真实登录接口
        response = logged_in_client.get("/get")
        assert response.status_code == 200

    @pytest.mark.webtest
    @allure.story("POST 请求")
    @allure.title("测试 POST JSON 数据")
    def test_post_with_allure(self, api_client):
        payload = {"name": "allure_test", "value": 123}
        with allure.step(f"发送 POST 请求，数据：{payload}"):
            response = api_client.post("/post", json=payload)
        with allure.step("验证状态码"):
            assert response.status_code == 200
        with allure.step("验证返回的 JSON 数据"):
            assert response.json()["json"]["name"] == "allure_test"