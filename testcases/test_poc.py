# testcases/test_new_feature.py
import pytest
import time

from common.basepage import BasePage
from loguru import logger
from pages.poc_page import PocPage

nickname = ["王宝强","黄雨溪"]

@pytest.mark.skip(reason="测试场景")
def test_nickname_success(logged_in_session):
    """测试连续点击制氧机加减挡位场景"""
    d = logged_in_session
    logger.info("🧪 开始执行制氧机界面测试")
    # 创建页面对象

    time.sleep(5)

    try:
        poc_page = PocPage(d)
        poc_page.poc_start()

        time.sleep(0.1)

        logger.success("✅ 登录失败测试通过")

    except AssertionError as e:
        logger.error(f"❌ 断言失败: {e}")
        raise
    except Exception as e:
        logger.error(f"❌ 测试执行失败: {e}")
        raise

    # finally:
    #     logger.info("🛑 自动停止应用...")
    #     try:
    #         d.app_stop("ke.fu")
    #     except:
    #         pass
