# 接口自动化测试框架

基于 Python + Pytest + YAML 的关键字驱动测试框架

## 技术栈
- Python 3.10+
- Pytest 9.0+ (测试框架)
- Requests 2.34+ (HTTP客户端)
- Allure 2.16+ (测试报告)
- PyYAML 6.0+ (数据驱动)
- Flask 3.1+ (Mock服务)

## 核心特性
- ✅ 关键字驱动 (YAML配置 → 自动执行)
- ✅ 会话管理 (Cookie/Session保持)
- ✅ Token自动提取与传递
- ✅ 支持变量替换 (${token} 跨步骤引用)
- ✅ Allure 精美报告
- ✅ 环境隔离 (dev/staging/prod)
- ✅ 敏感信息脱敏 (.env)

## 快速开始
```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 启动 Mock 服务
python mock_server/mock_server.py

# 3. 运行测试
pytest

# 4. 生成 Allure 报告
allure serve allure-results