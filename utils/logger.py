"""
统一日志配置
"""
import logging
import os
from datetime import datetime


def setup_logger(name: str = "test", log_level: str = "INFO", log_dir: str = "logs"):
    """
    配置并返回 logger 实例
    :param name: logger 名称
    :param log_level: 日志级别
    :param log_dir: 日志存放目录
    """
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)

    # 日志文件名包含日期
    log_file = os.path.join(log_dir, f"{name}_{datetime.now().strftime('%Y%m%d')}.log")

    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, log_level.upper()))

    # 避免重复添加 handler
    if logger.handlers:
        return logger

    # 文件 handler
    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    file_handler.setLevel(logging.DEBUG)

    # 控制台 handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)

    # 格式化
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger

# TODO日志文件只需保留本次执行日志如何实现


# 默认 logger
test_logger = setup_logger("auto_test")
