# conftest.py
import sys
import pytest
import uiautomator2 as u2
import time
from loguru import logger
from colorama import init, Fore, Back, Style
from common.log_utils import print_info, print_success, print_error, print_debug
# 初始化colorama（Windows必选，自动转换ANSI颜色）
init(autoreset=True, convert=True, strip=False)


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
    print_info(f"🔗 正在连接设备: {device_config['serial']}")
    try:
        d = u2.connect(device_config['serial'])
        print_success(f"✅ 设备连接成功: {d.device_info}")
    except Exception as e:
        print_error(f"❌ 通过序列号连接失败: {e}")
        try:
            d = u2.connect()
            print_success(f"✅ 自动连接成功: {d.device_info}")
        except Exception as e2:
            logger.critical(f"❌ 自动连接也失败: {e2}")
            raise ConnectionError("无法连接到任何设备")
    time.sleep(2)
    print_info("✅ 设备已就绪")
    yield d
    print_info("🧹 正在清理设备连接...")
    time.sleep(2)
    print_success("✅ 设备清理完成")