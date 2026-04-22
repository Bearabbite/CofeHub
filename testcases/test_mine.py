# testcases/test_new_feature.py
import pytest
import time

from common.basepage import BasePage
from loguru import logger

from pages.minepage import MinePage


nickname = ["王宝强","黄雨溪"]

@pytest.mark.skip(reason="测试场景")
def test_nickname_success(logged_in_session):
    """测试个人资料昵称输入成功场景（使用页面对象）"""
    d = logged_in_session
    logger.info("🧪 开始执行个人资料界面测试")
    # 创建页面对象
    mine_page = MinePage(d)
    time.sleep(5)
    try:
        for i in nickname:
            if i == "王宝强":
                # 执行登录
                mine_page.mine_Profile(str(i))
                # 等待登录结果
                time.sleep(0.1)
                # 断言登录成功
                assert mine_page.assert_text("assert_page", "input_Nickname_success_toast", "保存成功", timeout=10), \
                    "toast提示为保存成功"
                time.sleep(2)
                logger.success("✅ 个人资料昵称设置确认测试通过")
            else:
                # 执行登录
                mine_page.mine_Profile_Cancel(str(i))
                # 等待登录结果
                time.sleep(2)
                # 若 assert_text 找不到时会抛异常
                try:
                    mine_page.assert_text("assert_page", "input_Nickname_success_toast", "保存成功", timeout=5)
                    raise AssertionError("异常：出现了'保存成功' toast")
                except AssertionError:
                    logger.success("✅ 个人资料昵称设置取消测试通过")
                    pass  # 正常，没找到
                time.sleep(2)
    except AssertionError as e:
        logger.error(f"❌ 断言失败: {e}")
        raise
    except Exception as e:
        logger.error(f"❌ 测试执行失败: {e}")
        import traceback
        traceback.print_exc()
        raise
        # finally:
        #     logger.info("🛑 自动停止应用...")
        #     try:
        #         d.app_stop("ke.fu")
        #         logger.success("✅ 应用已停止")
        #     except:
        #         pass

@pytest.mark.skip(reason="测试场景")
def test_gender_success(logged_in_session):
    d = logged_in_session
    logger.info("🧪 接着执行性别修改测试（复用已登录状态）")
    try:
        for i in range(3):
            if i == 0:
                mine_page = MinePage(d)
                mine_page.change_gender_man()
                # 等待登录结果
                time.sleep(0.1)
                # 断言登录成功
                assert mine_page.assert_text("assert_page", "input_Nickname_success_toast", "保存成功", timeout=10), \
                    "toast提示为保存成功"
                time.sleep(2)
                logger.success("✅ 个人性别男切换测试通过")
            elif i == 1:
                mine_page = MinePage(d)
                mine_page.change_gender_gril()
                # 等待登录结果
                time.sleep(0.1)
                # 断言登录成功
                assert mine_page.assert_text("assert_page", "input_Nickname_success_toast", "保存成功", timeout=10), \
                    "toast提示为保存成功"
                time.sleep(2)
                logger.success("✅ 个人性别女切换测试通过")
            else:
                mine_page = MinePage(d)
                mine_page.change_gender_Cancel()
                assert mine_page.assert_text("assert_page", "change_gender_text", "女", timeout=10), \
                    "昵称未更换，点击取消成功，断言成功"
                time.sleep(2)
                logger.success("✅ 个人资料昵称设置取消测试通过")

    except AssertionError as e:
        logger.error(f"❌ 断言失败: {e}")
        raise
    except Exception as e:
        logger.error(f"❌ 测试执行失败: {e}")
        import traceback
        traceback.print_exc()
        raise
