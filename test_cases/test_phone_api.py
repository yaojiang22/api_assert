import allure
import pytest

from utils.config_loader import config
from api_client.client import ApiClient
from utils.runner_util import runner

class TestPhoneApi:
    #定义夹具管理链接
    # @pytest.fixture
    # def phone_client(self):
    #     print('校验开始')
    #     client=ApiClient('https://apis.juhe.cn/mobile')
    #     yield client
    #     print('校验结束')

    @allure.story("正向场景")
    @allure.title("查询有效手机号，应返回正确归属地")
    @pytest.mark.phone
    def test_valid_phone(self):
        my_var = {}
        data = config.get('phone_valid_api')
        allure.title(data['name'])
        for step in data['steps']:
            # print(step)
            for k, v in step.items():
                print(k, v)
                runner(k, v, my_var)