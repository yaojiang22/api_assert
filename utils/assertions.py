# 封装自定义断言

def assert_status_code(response, expected_code=200):
    response_code = response.status_code
    assert response_code == expected_code, \
        f'期望返回状态码{expected_code},实际返回状态码{response_code}'


def assert_business_code(response, expected_code=200, code_field="code"):
    business_code = response.json()[code_field]
    assert business_code == expected_code, f'期望返回业务码{expected_code},实际返回业务码{business_code}'


def assert_field_exists(data, field,default=None):
    result=False
    if '.' in field:
        keys=field.split('.')
        key = keys[-1]
        value = data
        for k in keys:
            if isinstance(value,dict):
                if key in value.keys():
                    result=True
                value = value.get(k,default)
    else:
        if field in data.keys():
            result=True
        value = data.get(field,default)
    assert result,f'字段{field}不在在返回体{data}中'
    # 检查字段值是否为空
    error_msg = f'字段{field}的值为空'
    if isinstance(value, str):
        assert value.strip() != '', error_msg
    else:
        assert value is not None, error_msg


def assert_field_value(data, field, expected_value,default=None):
    if '.' in field:
        keys=field.split('.')
        value = data
        for k in keys:
            if isinstance(value,dict):
                value = value.get(k,default)
            else:
                value = default
    else:
        value = data[field]
    assert value == expected_value, f'期望字段{field}值为{expected_value},实际值为{value}'
