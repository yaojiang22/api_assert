import yaml
import os
import jsonpath


class ConfigLoader:
    def __init__(self, config_path: str = None):
        if config_path is None:
            # 默认配置文件路径
            self.config_path = os.path.join(
                # 获取到项目根目录
                os.path.dirname(os.path.dirname(__file__)),
                "data", "config.yaml"
            )
        else:
            self.config_path = config_path
        self._config = None
        self._load()

    # 加载yaml配置文件
    def _load(self):
        with open(self.config_path, 'r', encoding="utf-8") as file:
            self._config = yaml.safe_load(file)

    # 获取配置文件内容
    def get(self, key: str = None,default=None) -> dict:
        # TDDO 写一个方法校验输入的key是否在配置文件中
        if key is None:
            return self._config
        elif '.' in key:
            keys = key.split('.')
            value = self._config
            for k in keys:
                if isinstance(value, dict):
                    value = value.get(k, default)
                else:
                    return default
            return value
        else:
            return self._config[key]
    # 获取配置值
    # def get(self, key: str, default=None):
    #     """获取配置值，支持点号分隔，如 'dev.base_url'"""
    #     keys = key.split('.')
    #     value = self._config
    #     for k in keys:
    #         if isinstance(value, dict):
    #             value = value.get(k, default)
    #         else:
    #             return default
    #     return value

    """当前环境的 base_url"""

    @property
    def base_url(self):
        # 默认值
        env = self._config.get("environment", "dev")
        return self._config.get(env, {}).get("base_url")

    @property
    def time_out(self):
        env = self._config.get("environment", "dev")
        return self._config.get(env, {}).get("time_out", 10)


# 全局单例
config = ConfigLoader()
