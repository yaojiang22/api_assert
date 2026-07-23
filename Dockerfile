# 使用官方 Python 镜像作为基础
FROM python:3.10-slim

# 设置工作目录
WORKDIR /app

# 配置 pip 镜像源
RUN pip config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple

# 先复制依赖文件（利用 Docker 缓存）
COPY requirements.txt .

# 安装依赖
RUN pip install --no-cache-dir -r requirements.txt

# 复制项目所有代码到容器
COPY . .

# 设置 PYTHONPATH，让容器能找到 utils/ 模块
ENV PYTHONPATH=/app

# 默认命令：运行所有测试并生成 Allure 结果
CMD ["pytest", "-v", "--alluredir=allure-results", "--maxfail=5"]