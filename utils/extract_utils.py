import jsonpath

#提取变量内容
"""
response:未json化的返回报文
attr_name: json
exp:$.data.body_html
"""
def extract(response, attr_name, exp):
    try:
        #特殊处理将文本格式的返回报文转换为json格式与python字典格式一致,并赋给response的json变量
        response.json = response.json()
    except AttributeError:
        response.json = {}
    #利用反射获取response的json变量值
    attr = getattr(response, attr_name)
    res = jsonpath.jsonpath(attr, exp)
    return res[0]
