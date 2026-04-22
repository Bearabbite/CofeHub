# conftest.py
import sys
import pytest
import uiautomator2 as u2
import time
from loguru import logger
from colorama import init, Fore, Back, Style

# 初始化colorama（Windows必选，自动转换ANSI颜色）
init(autoreset=True, convert=True, strip=False)

# 清除loguru默认处理器
logger.remove()

# ✅ 控制台输出（带颜色）
logger.add(
    sys.stdout,
    format=(
        "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
        "<level>{level: <8}</level> | "
        "<level>{message}</level>"
    ),
    level="DEBUG",
    colorize=True,  # 启用loguru内置颜色
    enqueue=True,   # 多线程安全
    filter=lambda record: record["level"].name in ["DEBUG", "INFO", "SUCCESS", "WARNING", "ERROR", "CRITICAL"]
)

# ✅ 文件输出（无颜色，避免日志文件混乱）
logger.add(
    "logs/test_log_{time}.log",
    rotation="1 day",
    retention="7 days",
    level="INFO",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {message}",
    encoding="utf-8"
)

# 自定义日志级别颜色（可选，增强可读性）
logger.level("DEBUG", color="<cyan>")
logger.level("INFO", color="<white>")
logger.level("SUCCESS", color="<green>")
logger.level("WARNING", color="<yellow>")
logger.level("ERROR", color="<red>")
logger.level("CRITICAL", color="<red><bold>")

# 以下保持原有fixture...
def pytest_configure(config):
    config.addinivalue_line("markers", "android: 标记为 Android 设备测试")
    config.addinivalue_line("markers", "app_test: 标记为应用功能测试")

@pytest.fixture(scope="session")
def device_config():
    return {
        'serial': '10AECY00PJ008K9',
        'platform_version': '14',
        'app_package': 'ke.fu',
        'app_activity': 'io.dcloud.PandoraEntry',
        'timeout': 30,
    }

@pytest.fixture(scope="session")
def device(device_config):
    logger.info(f"🔗 正在连接设备: {device_config['serial']}")
    try:
        d = u2.connect(device_config['serial'])
        logger.success(f"✅ 设备连接成功: {d.device_info}")
    except Exception as e:
        logger.error(f"❌ 通过序列号连接失败: {e}")
        try:
            d = u2.connect()
            logger.success(f"✅ 自动连接成功: {d.device_info}")
        except Exception as e2:
            logger.critical(f"❌ 自动连接也失败: {e2}")
            raise ConnectionError("无法连接到任何设备")
    time.sleep(2)
    logger.info("✅ 设备已就绪")
    yield d
    logger.info("🧹 正在清理设备连接...")
    time.sleep(2)
    logger.success("✅ 设备清理完成")