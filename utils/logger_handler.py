import logging
from utils.path_tool import get_abs_path
import os
import sys
from datetime import datetime

# 日志保存的根目录
LOG_ROOT = get_abs_path("logs")

# 确保日志的目录存在
os.makedirs(LOG_ROOT, exist_ok=True)

# 日志的格式配置  levelnames日志级别有：error错误 info信息 debug废话
DEFAULT_LOG_FORMAT = logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s'
    # 时间 - 名字 - 日志级别 - 文件名 - 文件哪一行 - 日志正文
)


def get_logger(
        name: str = "agent",
        console_level: int = logging.INFO,
        file_level: int = logging.DEBUG,
        log_file = None,
) -> logging.Logger:    # 返回类型
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    # 避免重复添加Handler
    if logger.handlers:
        return logger

    # 终端显示Handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(console_level)
    console_handler.setFormatter(DEFAULT_LOG_FORMAT)

    logger.addHandler(console_handler)

    # 文件Handler
    if not log_file:        # 日志文件的存放路径
        log_file = os.path.join(LOG_ROOT, f"{name}_{datetime.now().strftime('%Y%m%d')}.log")

    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    file_handler.setLevel(file_level)
    file_handler.setFormatter(DEFAULT_LOG_FORMAT)

    logger.addHandler(file_handler)

    # 添加启动标识
    startup_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    process_id = os.getpid()
    python_version = sys.version
    logger.info("=" * 80)
    logger.info(f"🚀 项目启动 - 时间: {startup_time}")
    logger.info(f"🆔 进程ID: {process_id}")
    logger.info(f"📁 日志文件: {log_file}")
    logger.info("=" * 80)

    return logger


# 快捷获取日志器
logger = get_logger()


if __name__ == '__main__':
    logger.info("信息日志")
    logger.error("错误日志")
    logger.warning("警告日志")
    logger.debug("调试日志")
    # 输出逻辑大于等于当前日志级别的信息才会保留输出
    # （即文件中有输出debug调试信息，而终端控制台中没有显示）