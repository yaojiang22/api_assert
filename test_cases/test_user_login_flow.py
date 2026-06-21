# tests/test_user_login_flow.py
import allure
import pytest
from utils.config_loader import config
from utils.runner_util import runner


@allure.feature("用户登录流程")
class TestUserLoginFlow:

    @allure.story("登录 → 获取Token → 查询订单")
    @allure.title("完整用户流程验证")
    @pytest.mark.flow
    def test_user_login_flow(self):
        # 从 YAML 加载流程配置
        flow = config.get("user_login_flow")
        steps = flow.get("steps", [])
        # 上下文变量容器（用于跨步骤传递数据）
        my_var = {}
        # 逐步骤执行
        for step in steps:
            for action, params in step.items():
                runner(action, params, my_var)

        # 验证最终上下文中有 token
        assert "token" in my_var, "未提取到 token"
        assert my_var["token"] is not None, "token 为空"

        allure.attach(
            str(my_var),
            "最终上下文变量",
            allure.attachment_type.TEXT
        )