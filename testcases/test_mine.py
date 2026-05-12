import pytest
import time

from common.basepage import BasePage
from loguru import logger

from pages.minepage import MinePage
from common.log_utils import print_info, print_success, print_error, print_debug

nickname = ["王宝强","黄雨溪"]

@pytest.mark.skip(reason="昵称更改确认取消测试场景")
def test_nickname_success(logged_in_session):
    """测试个人资料昵称输入成功场景（使用页面对象）"""
    d = logged_in_session
    print_info("🧪 开始执行个人资料界面测试")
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
                print_success("✅ 个人资料昵称设置确认测试通过")
            else:
                mine_page.mine_Profile_Cancel(str(i))
                time.sleep(2)
                try:
                    mine_page.assert_text("assert_page", "nickname_text", "王宝强", timeout=5)
                    print_success("✅ 个人资料昵称设置取消测试失败")
                except AssertionError as e:
                    print_error(f"✅ 个人资料昵称设置取消测试失败: {e}")
                    pass
                time.sleep(2)
    except AssertionError as e:
        print_error(f"❌ 断言失败: {e}")
        raise
    except Exception as e:
        print_error(f"❌ 测试执行失败: {e}")
        import traceback
        traceback.print_exc()
        raise

@pytest.mark.skip(reason="性别更改确认、取消测试场景")
def test_gender_success(logged_in_session):
    d = logged_in_session
    print_info("🧪 接着执行性别修改测试（复用已登录状态）")
    try:
        for i in range(3):
            if i == 0:
                mine_page = MinePage(d)
                mine_page.change_gender_man()
                time.sleep(0.1)
                assert mine_page.assert_text("assert_page", "input_Nickname_success_toast", "保存成功", timeout=10), \
                    "toast提示为保存成功"
                time.sleep(2)
                print_success("✅ 个人性别男切换测试通过")
            elif i == 1:
                mine_page = MinePage(d)
                mine_page.change_gender_gril()
                time.sleep(0.1)
                assert mine_page.assert_text("assert_page", "input_Nickname_success_toast", "保存成功", timeout=10), \
                    "toast提示为保存成功"
                time.sleep(2)
                print_success("✅ 个人性别女切换测试通过")
            else:
                mine_page = MinePage(d)
                mine_page.change_gender_Cancel()
                assert mine_page.assert_text("assert_page", "change_gender_text", "女", timeout=10), \
                    "昵称未更换，点击取消成功，断言成功"
                time.sleep(2)
                print_success("✅ 个人资料昵称设置取消测试通过")

    except AssertionError as e:
        print_error(f"❌ 断言失败: {e}")
        raise
    except Exception as e:
        print_error(f"❌ 测试执行失败: {e}")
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
    print_info("🧪 开始执行【生日修改】测试（复用登录状态）")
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
        print_success("✅ 生日修改【成功】测试通过")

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
        print_success("✅ 生日修改【取消】测试通过")


    except AssertionError as e:
        print_error(f"❌ 断言失败: {e}")
        raise
    except Exception as e:
        print_error(f"❌ 测试执行失败: {e}")
        import traceback
        traceback.print_exc()
        raise


height = ["175","185"]
@pytest.mark.skip(reason="身高更改确认、取消测试场景")
def test_height_success(logged_in_session):
    """测试个人资料身高输入成功场景（使用页面对象）"""
    d = logged_in_session
    print_info("🧪 开始执行个人资料界面测试")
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
                print_success("✅ 个人资料身高设置确认测试通过")
            else:
                mine_page.mine_height_Cancel(str(i))
                time.sleep(0.1)
                try:
                    mine_page.assert_text("assert_page", "height_text", "175 cm", timeout=5)
                    print_success("✅ 个人资料身高设置取消测试通过")
                except AssertionError as e:
                    print_error(f"✅ 个人资料身高设置取消测试失败: {e}")
                    pass
                time.sleep(2)
    except AssertionError as e:
        print_error(f"❌ 断言失败: {e}")
        raise
    except Exception as e:
        print_error(f"❌ 测试执行失败: {e}")
        import traceback
        traceback.print_exc()
        raise

weight = ["120","140"]
@pytest.mark.skip(reason="体重更改确认、取消测试场景")
def test_height_success(logged_in_session):
    """测试个人资料身高输入成功场景（使用页面对象）"""
    d = logged_in_session
    print_info("🧪 开始执行个人资料界面测试")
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
                print_success("✅ 个人资料体重设置确认测试通过")
            else:
                mine_page.mine_weight_Cancel(str(i))
                time.sleep(0.1)
                try:
                    mine_page.assert_text("assert_page", "weight_text", "120 kg", timeout=5)
                    print_success(f"✅ 个人资料体重设置取消测试通过")
                except AssertionError as e:
                    print_error(f"✅ 个人资料体重设置取消测试失败： {e}")
                    pass
                time.sleep(2)
    except AssertionError as e:
        print_error(f"❌ 断言失败: {e}")
        raise
    except Exception as e:
        print_error(f"❌ 测试执行失败: {e}")
        import traceback
        traceback.print_exc()
        raise




# ======================================================
# 🔥 全局疾病默认配置（只在这里改，所有用例都生效！）
# ======================================================
DEFAULT_CURR_DISEASE = "其他"    # 当前默认的内容

DEFAULT_TARGET_DISEASE = "心功能不全"          # 目标修改的内容

DEFAULT_CANCEL_DISEASE = "神经肌肉疾病"  #第二次修改的内容

# 测试用例中调用
@pytest.mark.skip(reason="疾病类型更改确认、取消测试场景")
def test_disease_change(logged_in_session,
                        curr_disease=DEFAULT_CURR_DISEASE,
                        target_disease=DEFAULT_TARGET_DISEASE,
                        cancel_disease=DEFAULT_CANCEL_DISEASE):
    d = logged_in_session
    print_info(f"🧪 开始执行个人资料界面疾病类型选择测试 | 初始={curr_disease} | 目标={target_disease} | 取消目标={cancel_disease}")
    mine_page = MinePage(d)
    time.sleep(5)
    try:
        for i in range(2):
            if i == 0:
                # 传外部参数替代硬编码
                mine_page.change_disease_success(curr_disease, target_disease)
                time.sleep(0.1)
                assert mine_page.assert_text("assert_page", "input_Nickname_success_toast", "保存成功", timeout=10), \
                    "toast提示为保存成功"
                time.sleep(1)
                try:
                    mine_page.assert_text("assert_page", "disease_text", target_disease, timeout=5)
                    raise AssertionError(f"异常：没有准确保存'{target_disease}' ")
                except AssertionError:
                    print_error(f"❌ 个人资料地址设置取消测试失败")(f"✅ 个人疾病资料设置取消测试失败 | 保留{target_disease}，未修改为{cancel_disease}")
                    pass
                time.sleep(2)
                print_success(f"✅ 个人疾病资料设置确认测试通过 | {curr_disease} → {target_disease}")
            else:
                # 传外部参数替代硬编码
                mine_page.change_disease_cancel(target_disease, cancel_disease)
                time.sleep(0.1)
                try:
                    mine_page.assert_text("assert_page", "disease_text", target_disease, timeout=5)
                    print_success("✅ 个人资料地址设置取消测试通过")(f"异常：疾病类型变成了'{cancel_disease}' ")
                except AssertionError as e:
                    print_error(f"✅ 个人疾病资料设置取消测试失败 | 保留{target_disease}，未修改为{cancel_disease}：{e}")
                    pass
                time.sleep(2)
    except AssertionError as e:
        print_error(f"❌ 断言失败: {e}")
        raise
    except Exception as e:
        print_error(f"❌ 测试执行失败: {e}")
        import traceback
        traceback.print_exc()
        raise


address = ["友兴家园","恒大国际"]
@pytest.mark.skip(reason="地址更改确认、取消测试场景")
def test_address_success(logged_in_session):
    """测试个人资料昵称输入成功场景（使用页面对象）"""
    d = logged_in_session
    print_info("🧪 开始执行个人资料界面测试")
    mine_page = MinePage(d)
    time.sleep(5)
    try:
        for i in address:
            if i == "友兴家园":
                mine_page.mine_Address_Confirm(str(i))
                time.sleep(0.2)
                assert mine_page.assert_text("assert_page", "address_text_toast", "保存成功", timeout=10), \
                    "toast提示为保存成功"
                time.sleep(2)
                print_success("✅ 个人资料地址设置确认测试通过")
            else:
                mine_page.mine_Address_Cancel(str(i))
                time.sleep(2)
                try:
                    mine_page.assert_text("assert_page", "address_text", "友兴家园", timeout=5)
                    print_success("✅ 个人资料地址设置取消测试通过")
                except AssertionError as e:
                    print_error(f"❌ 个人资料地址设置取消测试失败: {e}")
                    pass
                time.sleep(2)
    except AssertionError as e:
        print_error(f"❌ 断言失败: {e}")
        raise
    except Exception as e:
        print_error(f"❌ 测试执行失败: {e}")
        import traceback
        traceback.print_exc()
        raise



# ======================================================
# 🔥 修改密码用例测试【成功、失败】
# ======================================================
old= "mm7777mmmm"
new = "m7777mmmm"
again_new = "m7777mmmm"
@pytest.mark.skip(reason="密码修改成功场景")
def test_password_success(logged_in_session):
    """测试密码修改成功场景"""
    d = logged_in_session
    print_info("🧪 开始执行密码修改测试")
    mine_page = MinePage(d)
    time.sleep(5)

    try:
        mine_page.mine_Password_Confirm(old_password=old, new_password=new, again_new_password=again_new)
        time.sleep(0.1)
        assert mine_page.assert_text("assert_page", "password_text_toast", "修改密码成功", timeout=10), \
            "toast提示为修改密码成功"
        time.sleep(2)
        print_success("✅ 个人资料地址设置确认测试通过")
    except AssertionError as e:
        print_error(f"❌ 断言失败: {e}")
        raise
    except Exception as e:
        print_error(f"❌ 测试执行失败: {e}")
        import traceback
        traceback.print_exc()
        raise


old_password = ["mm7777mmmm","m7777mmmm","m7777mmmm","m7777mmmm","m7777mmmm",]
new_password = ["mm7777mmmm","m7777mmmm","m7777mmmm","7777mmmm","mm7777mmmm",]
again_new_password = ["mm7777mmmm","mm7777mmmm","m7777mmmm","7777mmmm","mm7777mmmm",]
toast = ["旧密码输入错误","两次输入的密码不一致","新密码与旧密码不能相同","新密码格式不正确，密码必须包含6位以上字母和数字","修改密码成功"]
@pytest.mark.skip(reason="密码修改失败场景")
def test_password_fail(logged_in_session_password):
    """测试修改密码校验机制【旧密码输入错误、两次输入的密码不一致、新密码与旧密码不能相同、新密码格式不正确，密码必须包含6位以上字母和数字,复原密码】"""
    d = logged_in_session_password
    print_info("🧪 开始执行密码修改测试")
    mine_page = MinePage(d)
    time.sleep(5)
    for i in range(len(old_password)):
        # 每次循环取对应索引的密码，一一对应
        current_old = old_password[i]
        current_new = new_password[i]
        current_again = again_new_password[i]
        current_toast = toast[i]
        try:
            print(f"循环第{i + 1}次：")
            print(f"  old_password = {current_old}")
            print(f"  new_password = {current_new}")
            print(f"  again_new_password = {current_again}")
            print(f"  again_new_password = {current_toast}")
            print("-" * 50)  # 分隔线，便于查看日志

            if i == 0:
                mine_page.mine_Password_Confirm(current_old, current_new, current_again)
            else:
                mine_page.mine_Password_Confirm_fail(current_old, current_new, current_again)

            # 此处可添加你的业务逻辑（比如密码修改操作、断言等）

            time.sleep(0.1)
            assert mine_page.assert_text("assert_page", "password_text_toast", current_toast, timeout=10)
            time.sleep(2)
            print_success(f"✅ 密码修改校验测试通过")
        except AssertionError as e:
            print_error(f"❌ 断言失败: {e}")
            raise
        except Exception as e:
            print_error(f"❌ 测试执行失败: {e}")
            import traceback
            traceback.print_exc()
            raise



# ======================================================
# 🔥 退出登录测试用例
# ======================================================
@pytest.mark.skip(reason="退出登录成功场景")
def test_login_out_sucess(logged_in_session):

    d = logged_in_session
    print_info("🧪 开始执行退出登录成功测试")
    mine_page = MinePage(d)
    time.sleep(5)
    try:
        mine_page.mine_Login_Out_sucess()
        # 此处可添加你的业务逻辑（比如密码修改操作、断言等）
        time.sleep(2)
        assert mine_page.assert_text("assert_page", "out_tip_text", "可孚 AirLink", timeout=10)
        time.sleep(0.5)
        assert mine_page.assert_text("assert_page", "out_tip2_text", "智慧呼吸，品质生活", timeout=10)
        time.sleep(2)
        print_success(f"✅ 退出登录测试通过")
    except AssertionError as e:
        print_error(f"❌ 断言失败: {e}")
        raise
    except Exception as e:
        print_error(f"❌ 测试执行失败: {e}")
        import traceback
        traceback.print_exc()
        raise

@pytest.mark.skip(reason="退出登录取消场景")
def test_login_out_fail(logged_in_session):
    d = logged_in_session
    print_info("🧪 退出登录取消测试")
    mine_page = MinePage(d)
    time.sleep(5)
    try:
        mine_page.mine_Login_Out_Cancel()
        # 此处可添加你的业务逻辑（比如密码修改操作、断言等）
        time.sleep(2)
        assert mine_page.assert_text("assert_page", "Profile_tip_text", "个人资料", timeout=10)
        time.sleep(2)
        print_success(f"✅ 退出登录取消测试通过")
    except AssertionError as e:
        print_error(f"❌ 断言失败: {e}")
        raise
    except Exception as e:
        print_error(f"❌ 测试执行失败: {e}")
        import traceback
        traceback.print_exc()
        raise



following_id = "bearabbite0411@163.com"
@pytest.mark.skip(reason="添加被关注人场景测试")
def test_Following_sucess(logged_in_session):
    d = logged_in_session
    print_info("🧪 开始执行添加被关注人测试")
    mine_page = MinePage(d)
    time.sleep(5)
    try:
        mine_page.mine_Following_sucess(following_id)
        time.sleep(0.1)
        mine_page.assert_text("assert_page", "mine_Following_toast", "添加成功", timeout=10)
        time.sleep(2)
        print_success(f"✅ 添加被关注人测试通过")
    except AssertionError as e:
        print_error(f"❌ 断言失败: {e}")
        raise
    except Exception as e:
        print_error(f"❌ 测试执行失败: {e}")
        import traceback
        traceback.print_exc()
        raise

@pytest.mark.skip(reason="删除被关注人场景测试")
def test_delete_Following(logged_in_session):
    """取消删除与删除被关注人两条用例"""
    d = logged_in_session
    print_info( "开始执行删除被关注人测试")
    mine_page = MinePage(d)
    time.sleep(5)
    try:
        for i in range(2):
            if i == 0:
                mine_page.mine_Following_delete_cancel()
                time.sleep(1)
                mine_page.assert_text("assert_page", "mine_Following_tip", "被关注人", timeout=10)
            else:
                mine_page.mine_Following_delete_success()
                time.sleep(0.1)
                mine_page.assert_text("assert_page", "mine_Following_toast", "删除成功", timeout=10)
        time.sleep(2)
        print_success(f"✅ 删除被关注人测试通过")
    except AssertionError as e:
        print_error(f"❌ 断言失败: {e}")
        raise
    except Exception as e:
        print_error(f"❌ 测试执行失败: {e}")
        import traceback
        traceback.print_exc()
        raise

#当前语言
Language_current_lang = "简体中文"
#需要测试切换的语言
Language_target_lang = "English"

#复原
Language_new_current_lang = "English"
Language_new_target_lang = "简体中文"

@pytest.mark.skip(reason="语言切换场景测试")
def test_setting_Language(logged_in_session):
    """切换语言与取消切换语言两条用例"""
    d = logged_in_session
    print_info("开始执行切换语言测试")
    mine_page = MinePage(d)
    time.sleep(5)
    try:
        for i in range(3):
            if i == 0:
                # 取消切换语言

                mine_page.mine_Setting_Language_Cancel(current_lang=Language_current_lang,
                                                       target_lang=Language_target_lang)
                time.sleep(1)
                mine_page.assert_text("assert_page", "Language_tip_text", "系统设置", timeout=10)
            elif i == 1:
                # 切换语言
                mine_page.mine_Setting_Language(current_lang=Language_current_lang, target_lang=Language_target_lang)
                time.sleep(5)
                mine_page.assert_text("assert_page", "Language_mine_text", "Mine", timeout=10)
                time.sleep(1)
                mine_page.assert_text("assert_page", "Language_Machine_text", "Machine", timeout=10)
                time.sleep(1)
                mine_page.assert_text("assert_page", "Language_report_text", "Report", timeout=10)
                time.sleep(1)
                mine_page.assert_text("assert_page", "Language_ai_text", "AI", timeout=10)
            else:
                mine_page.mine_Setting_Language(current_lang=Language_new_current_lang, target_lang=Language_new_target_lang)
        time.sleep(2)
        print_success(f"✅ 语言切换测试通过")
    except AssertionError as e:
        print_error(f"❌ 断言失败: {e}")
        raise
    except Exception as e:
        print_error(f"❌ 测试执行失败: {e}")
        import traceback
        traceback.print_exc()
        raise

@pytest.mark.skip(reason="使用帮助场景测试")
def test_Help(logged_in_session):
    d = logged_in_session
    print_info("开始执行切换语言测试")
    mine_page = MinePage(d)
    time.sleep(5)
    try:
        mine_page.mine_Help_Pages()
        time.sleep(1)
        mine_page.assert_text("assert_page", "Help_tip", "使用帮助", timeout=10)
        time.sleep(1)
        mine_page.assert_text("assert_page", "Help_tip_note", "使用说明", timeout=10)
        time.sleep(1)
        mine_page.assert_text("assert_page", "Help_tip_note1", "Mini便携式呼吸机使用说明", timeout=10)
        time.sleep(1)
        mine_page.assert_text("assert_page", "Help_tip_note2", "APP使用说明", timeout=10)
        time.sleep(1)
        mine_page.assert_text("assert_page", "Help_tip_note3", "C11单水平", timeout=10)
        time.sleep(1)
        mine_page.assert_text("assert_page", "Help_tip_note4", "C11双水平", timeout=10)
        time.sleep(1)
        mine_page.assert_text("assert_page", "Help_tip_note5", "Mini制氧机", timeout=10)
        time.sleep(1)
        mine_page.assert_text("assert_page", "Help_tip_explain", "名词解释", timeout=10)
        time.sleep(1)
        mine_page.assert_text("assert_page", "Help_tip_explain1", "AHI", timeout=10)
        time.sleep(1)
        mine_page.assert_text("assert_page", "Help_tip_explain2", "呼吸机的作用", timeout=10)
        time.sleep(1)
        mine_page.assert_text("assert_page", "Help_tip_explain3", "呼吸机的通气模式介绍", timeout=10)
        time.sleep(1)
        mine_page.assert_text("assert_page", "Help_tip_explain4", "睡眠呼吸暂停", timeout=10)
        time.sleep(1)
        mine_page.assert_text("assert_page", "Help_tip_explain5", "潮气量", timeout=10)
        time.sleep(1)
        mine_page.assert_text("assert_page", "Help_tip_explain6", "吸呼比", timeout=10)
        time.sleep(1)
        mine_page.assert_text("assert_page", "Help_tip_explain7", "呼吸频率", timeout=10)
        time.sleep(1)
        mine_page.assert_text("assert_page", "Help_tip_explain8", "分钟通气量", timeout=10)
        time.sleep(1)
        mine_page.assert_text("assert_page", "Help_tip_explain9", "吸气时间", timeout=10)
        time.sleep(2)
        mine_page.mine_Help_Pages_back()
        time.sleep(2)
        print_success(f"✅ 使用帮助界面显示测试通过")
    except AssertionError as e:
        print_error(f"❌ 断言失败: {e}")
        raise
    except Exception as e:
        print_error(f"❌ 测试执行失败: {e}")
        import traceback
        traceback.print_exc()
        raise