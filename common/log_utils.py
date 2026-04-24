# common/log_utils.py
import sys
import platform
import ctypes
from loguru import logger

# 全局标志，确保只初始化一次
_logger_initialized = False

def init_color_logger():
    global _logger_initialized
    if _logger_initialized:
        return  # 已初始化过，直接返回
    _logger_initialized = True

    # Windows 启用 ANSI 颜色支持
    if platform.system() == "Windows":
        try:
            kernel32 = ctypes.WinDLL('kernel32', use_last_error=True)
            hConsole = kernel32.GetStdHandle(-11)
            mode = ctypes.c_uint32()
            kernel32.GetConsoleMode(hConsole, ctypes.byref(mode))
            mode.value |= 0x0004  # 启用虚拟终端
            kernel32.SetConsoleMode(hConsole, mode)
        except:
            pass

    # 移除默认日志处理器
    logger.remove()

    # 自定义彩色格式
    LOG_FORMAT = (
        "<white>{time:YYYY-MM-DD HH:mm:ss}</white> | "
        "<level>{level: <8}</level> | "
        "<white>{message}</white>"
    )

    # 强制指定各级别颜色
    logger.level("INFO", color="<cyan>")
    logger.level("SUCCESS", color="<green>")
    logger.level("WARNING", color="<yellow>")
    logger.level("ERROR", color="<red>")
    logger.level("DEBUG", color="<magenta>")

    # 添加彩色控制台输出
    logger.add(
        sys.stdout,
        format=LOG_FORMAT,
        level="DEBUG",
        colorize=True,
        enqueue=True
    )

# 封装通用彩色打印函数（供所有文件调用）
def print_info(msg):
    logger.info(msg)

def print_success(msg):
    logger.success(msg)

def print_warning(msg):
    logger.warning(msg)

def print_error(msg):
    logger.error(msg)

def print_debug(msg):
    logger.debug(msg)

# 导入时自动初始化（只执行一次）
init_color_logger()