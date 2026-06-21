import yaml
import os
import re
from dotenv import load_dotenv
from pathlib import Path


env_path = Path(__file__).parent.parent / '.env'
#将env文件配置加载到环境变量中
load_dotenv(env_path)

class ConfigLoader:
    def __init__(self, config_path: str = None):
        if config_path is None:
            # 默认配置文件路径
            self.config_path = Path(__file__).parent.parent / "data" / "config.yaml"
        else:
            self.config_path = Path(config_path)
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
        else:
            value = self._config[key]
        if isinstance(value, str):
            pattern = r'\$\{([^}]+)\}'
            def replacer(match):
                #第一个捕获组${}里面内容
                env_key = match.group(1)
                #从环境变量中获取隐私信息值
                env_value = os.getenv(env_key)
                if env_value is None:
                    # 如果没有找到环境变量，保留原值并打印警告
                    print(f" 警告: 环境变量 {env_key} 未设置，请检查 .env 文件")
                    #整个匹配到的字符串${JUHE_API_KEY}
                    return match.group(0)
                return env_value

            value = re.sub(pattern, replacer, value)
        elif isinstance(value, dict):
            # 递归处理字典中的值
            for k, v in value.items():
                value[k] = self._replace_env_vars(v)
        elif isinstance(value, list):
            # 递归处理列表中的值
            value = [self._replace_env_vars(item) for item in value]
        return value

    def _replace_env_vars(self, value):
        """递归替换字符串中的 ${ENV_VAR}"""
        if isinstance(value, str):
            pattern = r'\$\{([^}]+)\}'
            def replacer(match):
                env_key = match.group(1)
                env_value = os.getenv(env_key)
                if env_value is None:
                    print(f"⚠️ 警告: 环境变量 {env_key} 未设置，请检查 .env 文件")
                    return match.group(0)
                return env_value

            return re.sub(pattern, replacer, value)
        elif isinstance(value, dict):
            return {k: self._replace_env_vars(v) for k, v in value.items()}
        elif isinstance(value, list):
            return [self._replace_env_vars(item) for item in value]
        return value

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
