def validator(response, **kwargs):
    """响应校验器"""
    if 'status_code' in kwargs:
        assert response.status_code == kwargs['status_code'], \
            f"状态码期望 {kwargs['status_code']}，实际 {response.status_code}"

    if 'json' in kwargs:
        resp_json = response.json()
        for key, val in kwargs['json'].items():
            if val == "*":
                assert key in resp_json, f"缺少字段: {key}"
            else:
                assert resp_json.get(key) == val, \
                    f"字段 {key} 期望 {val}，实际 {resp_json.get(key)}"