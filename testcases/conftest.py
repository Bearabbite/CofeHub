# testcases/conftest.py
import pytest
from loguru import logger

# testcases/conftest.py
import pytest
import time
from loguru import logger

from pages.login_page import LoginPage


@pytest.fixture(scope="function")  # 改为 function 级别，每次测试都清空
def start_app(device, device_config):
    """启动应用（每次测试前清空应用数据）"""
    app_package = device_config['app_package']

    logger.info(f"🧹 清空应用数据: {app_package}")
    try:
        # 清空应用数据（这会清除登录状态、缓存等）
        device.app_clear(app_package)
        logger.success(f"✅ 已清空应用数据: {app_package}")
    except Exception as e:
        logger.warning(f"⚠️ 清空应用数据失败: {e}")

    logger.info("🚀 启动应用...")
    try:
        device.app_start(app_package, wait=True)
        logger.success(f"✅ 应用启动成功: {app_package}")
    except Exception as e:
        logger.error(f"❌ 应用启动失败: {e}")
        raise

    time.sleep(5)  # 等待应用启动完成
    yield device


# @pytest.fixture(scope="module")
def close_app(device, device_config):
    """关闭应用（模块级）"""
    yield
    logger.info("🛑 手动停止应用...")
    try:
        device.app_stop(device_config['app_package'])
        logger.success(f"✅ 应用已停止: {device_config['app_package']}")
    except Exception as e:
        logger.warning(f"⚠️ 应用停止失败: {e}")


# testcases/conftest.py
import pytest
import time
from loguru import logger
from pages.login_page import LoginPage


@pytest.fixture(scope="function")
def logged_in_device(start_app):
    """
    已登录设备 Fixture
    每个测试用例都会获得一个独立的登录状态
    """
    d = start_app
    logger.info("🔐 执行自动登录...")

    # 执行登录
    login_page = LoginPage(d)
    login_page.login("15675196053", "mm7777mmmm")

    # 简单验证
    time.sleep(2)
    logger.success("✅ 登录完成，设备就绪")

    return d


@pytest.fixture(scope="session")
def logged_in_session(device, device_config):
    """
    会话级已登录设备
    整个测试会话共享同一个登录状态
    """
    logger.info("🔐 执行会话级登录...")

    # 清空并启动
    device.app_clear(device_config['app_package'])
    device.app_start(device_config['app_package'], wait=True)
    time.sleep(3)

    # 登录
    login_page = LoginPage(device)
    login_page.login("15675196053", "mm7777mmmm")

    time.sleep(2)
    logger.success("✅ 会话登录完成")

    yield device