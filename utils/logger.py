import logging

from datetime import datetime

from .path_tool import get_absolute_path

LOG_ROOT = get_absolute_path('logs')  # log 文件存放路径
LOG_ROOT.mkdir(exist_ok=True)

FORMATTER = logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)s - %(message)s'
)

def get_logger(
        name: str = 'agent',
        console_level: int = logging.INFO,
        file_level: int = logging.DEBUG,
        log_file_path=None
):
    logger = logging.getLogger(name=name)
    logger.setLevel(logging.DEBUG)

    # 避免重复添加 handler
    if logger.handlers:
        return logger
    
    # 控制台 handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(console_level)
    console_handler.setFormatter(FORMATTER)
    logger.addHandler(console_handler)

    # 文件 handler
    if log_file_path is None:
        log_file_path = LOG_ROOT / f'{name}_{datetime.now().strftime('%Y%m%d')}.log'
    file_handler = logging.FileHandler(log_file_path, encoding='utf-8')
    file_handler.setLevel(file_level)
    file_handler.setFormatter(FORMATTER)
    logger.addHandler(file_handler)

    return logger

logger = get_logger()
