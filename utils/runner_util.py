import requests
from utils.responses_validator import validator
import logging
import re
import allure
from requests import RequestException
from utils.extract_utils import extract
logger = logging.getLogger("pytest")

def runner(k, v, my_var):
    result = False
    try:
        match k:
            # 发送请求
            case 'request':
                with allure.step(f"发送请求: {v.get('method', 'GET')} {v.get('url')}"):
                    # 替换 URL 中的变量
                    v['url'] = _replace_vars_in_value(v['url'], my_var)
                    # 替换 json 中的变量
                    if 'json' in v:
                        v['json'] = _replace_vars_in_value(v['json'], my_var)
                    # 替换 headers 中的变量
                    if 'headers' in v:
                        v['headers'] = _replace_vars_in_value(v['headers'], my_var)
                    if 'params' in v:
                        v['params'] = _replace_vars_in_value(v['params'], my_var)
                    # 替换 data 中的变量
                    if 'data' in v:
                        v['data'] = _replace_vars_in_value(v['data'], my_var)
                    my_var['resp'] = requests.request(**v, timeout=10)  # 字典使用**
                    print('返回报文：', my_var['resp'].json())
            # 断言响应
            case 'response':
                with allure.step(f"校验响应: 期望状态码 {v.get('status_code', 'N/A')}"):
                    logger.info("执行响应校验...")
                    validator(my_var['resp'], **v)
                    result = True
            # 变量提取
            case 'extract':
                with allure.step("提取变量"):
                    for var_name, var_exp in v.items():
                        if isinstance(var_exp, dict):
                            value = extract(my_var['resp'], **var_exp)
                        if isinstance(var_exp, list):
                            value = extract(my_var['resp'], *var_exp)
                        if isinstance(var_exp, str):
                            value = extract(my_var['resp'],'json',var_exp)
                        my_var[var_name] = value
                        # Allure记录提取的变量
                        allure.attach(
                            str(value),
                            f"提取变量: {var_name}",
                            allure.attachment_type.TEXT
                        )
    except TimeoutError:
        raise AssertionError(f"请求超时: {v.get('url')}")

    except RequestException as e:
        raise AssertionError(f"请求异常: {e}")
    else:
        return result

def _replace_vars_in_string(text, context)->str:
    if not isinstance(text, str):
        return text
    """递归替换字符串中的 ${var_name}"""
    pattern = r'\$\{([^}]+)\}'
    def replacer(match):
        var_name = match.group(1)
        value=context.get(var_name)
        if value is None:
            # 如果变量不存在，打印警告并保留原值
            logger.warning(f"⚠️ 变量 '{var_name}' 未在上下文中找到，保持原值")
            return match.group(0)
        return str(value)
    return re.sub(pattern, replacer, text)


def _replace_vars_in_dict(data, context: dict):
    """
    递归替换字典中所有字符串的 ${变量名}

    支持:
        - 普通字符串: "Bearer ${token}"
        - 嵌套字典: {"auth": {"token": "${token}"}}
        - 列表: ["${user_id}", "fixed_value"]
    """
    if isinstance(data, dict):
        return {k: _replace_vars_in_dict(v, context) for k, v in data.items()}
    elif isinstance(data, list):
        return [_replace_vars_in_list(item, context) for item in data]
    elif isinstance(data, str):
        return _replace_vars_in_string(data, context)
    else:
        return data

def _replace_vars_in_list(data_list, context: dict):
    """替换列表中的变量"""
    return [_replace_vars_in_value(item, context) for item in data_list]


def _replace_vars_in_value(value, context: dict):
    """
    通用变量替换入口（兼容 dict/list/str/其他类型）
    """
    if isinstance(value, dict):
        return _replace_vars_in_dict(value, context)
    elif isinstance(value, list):
        return _replace_vars_in_list(value, context)
    elif isinstance(value, str):
        return _replace_vars_in_string(value, context)
    else:
        return value
