import requests
from utils.logger import test_logger as logger


logger.info("测试日志输出")
logger.error("模拟错误")

"""API 客户端封装类"""


class ApiClient:
    """初始化客户端"""

    def __init__(self, base_url: str, time_out: int = 10):
        self.base_url = base_url
        self.time_out = time_out
        self.session = requests.session()

    """设置公共请求头"""

    def set_headers(self, headers: dict):
        self.session.headers.update(headers)

    """设置 Bearer Token"""

    def set_auth_token(self, token: str):
        self.session.headers.update({"Authorization": f"Bearer {token}"})

    @classmethod
    def from_config(cls):
        """从全局配置创建客户端实例"""
        from utils.config_loader import config
        return cls(base_url=config.base_url, time_out=config.time_out)

    """发送 GET 请求"""
    def get(self, endpoint: str, params: dict = None, **kwargs):
        url = f"{self.base_url}{endpoint}"
        logger.info(f"GET {url}, params={params}")
        response = self.session.get(
            url, params=params,
            timeout=kwargs.get('timeout', self.time_out)
        )
        logger.info(f"Response status: {response.status_code}")
        return response


    """发送 POST 请求"""
    def post(self, endpoint: str, data: dict = None, json: dict = None, **kwargs):
        url = f"{self.base_url}{endpoint}"
        print("url:",url)
        logger.info(f"POST {url}, data={data}, json={json}")
        response = self.session.post(
            url, data=data, json=json,
            timeout=kwargs.get('timeout', self.time_out)
        )
        logger.info(f"Response status: {response.status_code}")
        return response
# TODO 可以使用requests.request方法实现统一发送不同形式请求
