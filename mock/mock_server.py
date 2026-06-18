from flask import Flask, request, jsonify
import uuid
import datetime

app = Flask(__name__)

# 模拟“数据库”存储已颁发的token
TOKEN_STORE = {}

# ---------- 模拟的登录接口 ----------
@app.route('/api/login', methods=['POST'])
def login():
    """
    请求体: {"username": "admin", "password": "123456"}
    返回: {"code": 200, "msg": "success", "data": {"token": "xxxxx"}}
    """
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    # 1. 校验用户名密码（这里写死admin/123456）
    if username == 'admin' and password == '123456':
        # 2. 生成一个随机的token
        new_token = str(uuid.uuid4())
        # 3. 模拟存储token（并设定过期时间，这里模拟2小时后过期）
        TOKEN_STORE[new_token] = {
            "username": username,
            "created_at": datetime.datetime.now().isoformat(),
            "expires_in": 7200  # 2小时
        }
        return jsonify({
            "code": 200,
            "msg": "登录成功",
            "data": {"token": new_token}
        })
    else:
        return jsonify({
            "code": 401,
            "msg": "用户名或密码错误"
        }), 401


# ---------- 模拟的需要登录的业务接口 ----------
@app.route('/api/order/list', methods=['GET'])
def get_order_list():
    """
    请求头: Authorization: Bearer <token>
    返回: {"code": 200, "data": [{"order_id": 1, "amount": 100}]}
    """
    # 1. 从请求头获取token
    auth_header = request.headers.get('Authorization')
    if not auth_header or not auth_header.startswith('Bearer '):
        return jsonify({"code": 401, "msg": "缺少或无效的Authorization头"}), 401

    token = auth_header.split(' ')[1]

    # 2. 校验token是否在“数据库”中
    if token not in TOKEN_STORE:
        return jsonify({"code": 401, "msg": "token无效或已过期"}), 401

    # 3. 模拟业务数据返回
    return jsonify({
        "code": 200,
        "msg": "success",
        "data": [
            {"order_id": 1, "amount": 99.9, "status": "paid"},
            {"order_id": 2, "amount": 199.9, "status": "pending"}
        ]
    })


# ---------- 模拟的登出接口 ----------
@app.route('/api/logout', methods=['POST'])
def logout():
    """可选，清除token"""
    auth_header = request.headers.get('Authorization')
    if auth_header and auth_header.startswith('Bearer '):
        token = auth_header.split(' ')[1]
        if token in TOKEN_STORE:
            del TOKEN_STORE[token]
            return jsonify({"code": 200, "msg": "登出成功"})
    return jsonify({"code": 400, "msg": "登出失败"}), 400


if __name__ == '__main__':
    # 启动服务，监听所有网卡，端口5000
    app.run(host='0.0.0.0', port=5000, debug=True)