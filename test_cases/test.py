import yaml
import jsonpath
import requests
# with open(r'D:\PythonProject\api_assert\data\config.yaml', 'r' ,encoding="utf-8") as file:
#     data = yaml.safe_load(file)
#     print(data)
#     base_url=jsonpath.jsonpath(data,'$.dev.base_url')
#     print(base_url)
#     dev=data.get('dev')
#     dev_url=dev.get('base_url')
#     print(dev_url)
#     result=data.get("environment", "dev")
#     print(result)

# method = 'post'
# url = 'http://116.62.63.211/shop/api.php'
# resp = requests.request('post', url, json={
#     "a": 1
# })
# print(resp)
# resp2=requests.session().post(url,json={
#     "a": 1
# })
# print(resp2)
#
# url_test='https://httpbin.org'
# resp3=requests.session().get(url_test,params={"key": "value"})
# print(resp3)

from utils.config_loader import config

# data = config.get('phone_valid_api')
# print(data['name'])

# params={'phone':'18888888888','key':'cc4c955e2e541969bcf0f5f9eb0b1540','dtype':'json'}
# resp=requests.request('GET','https://apis.juhe.cn/mobile/get',json=params)
# print(resp.json()['resultcode'])


# response = requests.request('GET','http://127.0.0.1:5000//api/order/list')
# print(response)

# def assert_field_exists(data, field,default=None):
#     result=False
#     if '.' in field:
#         keys=field.split('.')
#         key = keys[-1]
#         value = data
#         for k in keys:
#             if isinstance(value,dict):
#                 if key in value.keys():
#                     result=True
#                 value = value.get(k,default)
#     else:
#         if field in data.keys():
#             result=True
#         value = data.get(field,default)
#     return value,result
# test_dict={'server': {'web':{'name':'admin','password':'123'}}}
# print(assert_field_exists(test_dict,'name'))

from utils.config_loader import config

data = config.get('user_login_flow')
print(data)
