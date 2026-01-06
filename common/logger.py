import os
from pathlib import Path

from nb_log import get_logger

from common.config import Config


def get_log_dir():
    """获取日志目录路径

    从配置中读取日志目录设置，如果未配置则使用默认值 'logs'。
    确保日志目录存在，不存在则自动创建。

    Returns:
        str: 完整的日志目录绝对路径
    """
    log_dir = Config.get_str("server.log_dir", "logs")
    project_dir = Config.get_project_path()

    dist_log_dir = os.path.join(project_dir, log_dir)
    if not os.path.exists(dist_log_dir):
        os.makedirs(dist_log_dir)
    return dist_log_dir


# 创建日志文件夹
log_path = Path(get_log_dir())


def get_log_level_int(log_level: str) -> int:
    if log_level == "DEBUG":
        return 10
    elif log_level == "INFO":
        return 20
    elif log_level == "WARNING":
        return 30
    elif log_level == "ERROR":
        return 40
    elif log_level == "CRITICAL":
        return 50
    else:
        return 20


app_logger = get_logger(
    "app",
    log_path=log_path.resolve(),
    log_filename=Config.get("app.log_filename", "app.log"),
    log_level_int=get_log_level_int(Config.get("app.log_level", "DEBUG")),
    log_file_size=Config.get("app.log_file_size", 100),
    log_file_handler_type=Config.get("app.log_file_handler_type", 1),
    formatter_template=Config.get("app.formatter_template", 5),
)

mcp_logger = get_logger(
    "mcp",
    log_path=log_path.resolve(),
    log_filename=Config.get("mcp.log_filename", "mcp.log"),
    log_level_int=get_log_level_int(Config.get("mcp.log_level", "DEBUG")),
    log_file_size=Config.get("mcp.log_file_size", 100),
    log_file_handler_type=Config.get("mcp.log_file_handler_type", 1),
    formatter_template=Config.get("mcp.formatter_template", 5),
)
