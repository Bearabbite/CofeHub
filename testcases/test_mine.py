import pytest
import time

from common.basepage import BasePage
from loguru import logger

from pages.minepage import MinePage


nickname = ["王宝强","黄雨溪"]

@pytest.mark.skip(reason="昵称更改确认取消测试场景")
def test_nickname_success(logged_in_session):
    """测试个人资料昵称输入成功场景（使用页面对象）"""
    d = logged_in_session
    logger.info("🧪 开始执行个人资料界面测试")
    mine_page = MinePage(d)
    time.sleep(5)
    try:
        for i in nickname:
            if i == "王宝强":
                mine_page.mine_Profile(str(i))
                time.sleep(0.1)
                assert mine_page.assert_text("assert_page", "input_Nickname_success_toast", "保存成功", timeout=10), \
                    "toast提示为保存成功"
                time.sleep(2)
                logger.success("✅ 个人资料昵称设置确认测试通过")
            else:
                mine_page.mine_Profile_Cancel(str(i))
                time.sleep(2)
                try:
                    mine_page.assert_text("assert_page", "nickname_text", "王宝强", timeout=5)
                    raise AssertionError("异常：出现了'黄雨溪' ")
                except AssertionError:
                    logger.success("✅ 个人资料昵称设置取消测试通过")
                    pass
                time.sleep(2)
    except AssertionError as e:
        logger.error(f"❌ 断言失败: {e}")
        raise
    except Exception as e:
        logger.error(f"❌ 测试执行失败: {e}")
        import traceback
        traceback.print_exc()
        raise

@pytest.mark.skip(reason="性别更改确认、取消测试场景")
def test_gender_success(logged_in_session):
    d = logged_in_session
    logger.info("🧪 接着执行性别修改测试（复用已登录状态）")
    try:
        for i in range(3):
            if i == 0:
                mine_page = MinePage(d)
                mine_page.change_gender_man()
                time.sleep(0.1)
                assert mine_page.assert_text("assert_page", "input_Nickname_success_toast", "保存成功", timeout=10), \
                    "toast提示为保存成功"
                time.sleep(2)
                logger.success("✅ 个人性别男切换测试通过")
            elif i == 1:
                mine_page = MinePage(d)
                mine_page.change_gender_gril()
                time.sleep(0.1)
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

# ======================================================
# 🔥 全局生日默认配置（只在这里改，所有用例都生效！）
# ======================================================
BIRTH_DEFAULT_CURR_YEAR = 2000    # 当前默认年份
BIRTH_DEFAULT_CURR_MONTH = 7     # 当前默认月份
BIRTH_DEFAULT_CURR_DAY = 13        # 当前默认日期

BIRTH_TARGET_YEAR = 2000          # 目标年份
BIRTH_TARGET_MONTH = 4            # 目标月份
BIRTH_TARGET_DAY = 11             # 目标日期

BIRTH_CANCEL_TARGET_YEAR = 2000   # 第二次修改的目标年份
BIRTH_CANCEL_TARGET_MONTH = 10    # 第二次修改的目标月份
BIRTH_CANCEL_TARGET_DAY = 9       # 第二次修改的目标日期

@pytest.mark.skip(reason="出生日期更改确认、取消测试场景")
def test_Birth_success(logged_in_session):
    d = logged_in_session
    logger.info("🧪 开始执行【生日修改】测试（复用登录状态）")
    try:
        mine_page = MinePage(d)

        # 1. 修改生日 → 确定
        mine_page.change_birth_success(
            BIRTH_DEFAULT_CURR_YEAR, BIRTH_TARGET_YEAR,
            BIRTH_DEFAULT_CURR_MONTH, BIRTH_TARGET_MONTH,
            BIRTH_DEFAULT_CURR_DAY, BIRTH_TARGET_DAY
        )
        time.sleep(0.1)
        assert mine_page.assert_text("assert_page", "input_Nickname_success_toast", "保存成功", timeout=10), \
            "生日修改成功断言成功"
        logger.success("✅ 生日修改【成功】测试通过")

        time.sleep(2)

        # 2. 修改生日 → 取消
        mine_page.change_birth_cancel(
            BIRTH_TARGET_YEAR, BIRTH_CANCEL_TARGET_YEAR,
            BIRTH_TARGET_MONTH, BIRTH_CANCEL_TARGET_MONTH,
            BIRTH_TARGET_DAY, BIRTH_CANCEL_TARGET_DAY
        )
        final_birthday = mine_page.get_birthday_text()
        assert mine_page.assert_text("assert_page", "brith_text", "2000-04-11", timeout=10), \
            "生日修改成功断言成功"
        logger.success("✅ 生日修改【取消】测试通过")


    except AssertionError as e:
        logger.error(f"❌ 断言失败: {e}")
        raise
    except Exception as e:
        logger.error(f"❌ 测试执行失败: {e}")
        import traceback
        traceback.print_exc()
        raise


height = ["175","185"]
@pytest.mark.skip(reason="身高更改确认、取消测试场景")
def test_height_success(logged_in_session):
    """测试个人资料身高输入成功场景（使用页面对象）"""
    d = logged_in_session
    logger.info("🧪 开始执行个人资料界面测试")
    mine_page = MinePage(d)
    time.sleep(5)
    try:
        for i in height:
            if i == "175":
                mine_page.mine_height_confirm(str(i))
                time.sleep(0.1)
                assert mine_page.assert_text("assert_page", "input_Nickname_success_toast", "保存成功", timeout=10), \
                    "toast提示为保存成功"
                time.sleep(2)
                logger.success("✅ 个人资料身高设置确认测试通过")
            else:
                mine_page.mine_height_Cancel(str(i))
                time.sleep(0.1)
                try:
                    mine_page.assert_text("assert_page", "height_text", "175 cm", timeout=5)
                    raise AssertionError("异常：出现了'185 cm' ")
                except AssertionError:
                    logger.success("✅ 个人资料身高设置取消测试通过")
                    pass
                time.sleep(2)
    except AssertionError as e:
        logger.error(f"❌ 断言失败: {e}")
        raise
    except Exception as e:
        logger.error(f"❌ 测试执行失败: {e}")
        import traceback
        traceback.print_exc()
        raise

weight = ["120","140"]
@pytest.mark.skip(reason="身高更改确认、取消测试场景")
def test_height_success(logged_in_session):
    """测试个人资料身高输入成功场景（使用页面对象）"""
    d = logged_in_session
    logger.info("🧪 开始执行个人资料界面测试")
    mine_page = MinePage(d)
    time.sleep(5)
    try:
        for i in weight:
            if i == "120":
                mine_page.mine_weight_confirm(str(i))
                time.sleep(0.1)
                assert mine_page.assert_text("assert_page", "input_Nickname_success_toast", "保存成功", timeout=10), \
                    "toast提示为保存成功"
                time.sleep(2)
                logger.success("✅ 个人资料身高设置确认测试通过")
            else:
                mine_page.mine_weight_Cancel(str(i))
                time.sleep(0.1)
                try:
                    mine_page.assert_text("assert_page", "weight_text", "120 kg", timeout=5)
                    raise AssertionError("异常：出现了'140 kg' ")
                except AssertionError:
                    logger.success("✅ 个人资料身高设置取消测试通过")
                    pass
                time.sleep(2)
    except AssertionError as e:
        logger.error(f"❌ 断言失败: {e}")
        raise
    except Exception as e:
        logger.error(f"❌ 测试执行失败: {e}")
        import traceback
        traceback.print_exc()
        raise

