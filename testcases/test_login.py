# 修改 testcases/test_login.py
import pytest
import time
from pages.login_page import LoginPage
from loguru import logger
from common.log_utils import print_info, print_success, print_error, print_debug

@pytest.mark.skip(reason="跳过测试登录成功场景")
def test_login_success(start_app):
    """测试登录成功场景（使用页面对象）"""
    d = start_app
    print_info("🧪 开始执行登录成功测试")

    time.sleep(5)

    try:
        # 创建页面对象
        login_page = LoginPage(d)

        # 执行登录
        login_page.login("15675196053", "mm7777mmmm")

        # 等待登录结果
        time.sleep(0.1)

        # 断言登录成功
        assert login_page.assert_text("assert_page", "login_success_toast", "登录成功", timeout=10), \
            "toast提示为登陆成功"
        time.sleep(2)
        #断言登陆后文本内容
        assert login_page.assert_text("assert_page", "login_success_element", "选择您的设备", timeout=10), \
            "页面标题是“选择您的设备”"


        print_success("✅ 登录成功测试通过")

    except AssertionError as e:
        print_error(f"❌ 断言失败: {e}")
        raise
    except Exception as e:
        print_error(f"❌ 测试执行失败: {e}")
        import traceback
        traceback.print_exc()
        raise

    finally:
        print_info("🛑 自动停止应用...")
        try:
            d.app_stop("ke.fu")
            print_success("✅ 应用已停止")
        except:
            pass


WRONG_PHONE_CREDENTIALS = [
    # (手机号码, 密码, 期望的错误信息)
    ("", "mm7777mmmm", "请输入账号"),
    ("15675196053", "", "请输入密码"),
    ("15675196053", "mm7777oooo", "密码输入错误"),
    ("156751960", "mm7777mmmm", "手机号码不存在或有误"),
    ("156751964", "mm7777mm", "手机号码不存在或有误")
]

@pytest.mark.skip(reason="测试登录失败场景")
@pytest.mark.parametrize("phone, password, expected_error", WRONG_PHONE_CREDENTIALS)
def test_login_failed(start_app, phone, password, expected_error):
    """测试登录失败场景"""
    d = start_app
    print_info("🧪 开始执行登录失败测试")

    time.sleep(5)

    try:
        login_page = LoginPage(d)

        # 使用错误的密码
        login_page.login(phone, password)

        time.sleep(0.1)

        # 断言登录失败Toast
        assert login_page.assert_text("assert_page", "error_message", expected_error, timeout=10), \
            f"期望错误信息 '{expected_error}' 未出现"

        print_success("✅ 登录失败测试通过")

    except AssertionError as e:
        print_error(f"❌ 断言失败: {e}")
        raise
    except Exception as e:
        print_error(f"❌ 测试执行失败: {e}")
        raise

    finally:
        print_info("🛑 自动停止应用...")
        try:
            d.app_stop("ke.fu")
        except:
            pass


@pytest.mark.skip(reason="跳过测试邮箱登录成功场景")
def test_email_login_success(start_app):
    """测试邮箱登录成功场景（使用页面对象）"""
    d = start_app
    print_info("🧪 开始执行邮箱登录成功测试")

    time.sleep(5)

    try:
        # 创建页面对象
        login_page = LoginPage(d)

        # 执行登录
        login_page.email_login("bearabbite0411@163.com", "mm7777mmmm")

        # 等待登录结果
        time.sleep(0.1)

        # 断言登录成功
        assert login_page.assert_text("assert_page", "login_success_toast", "登录成功", timeout=10), \
            "toast提示为登陆成功"
        time.sleep(2)
        # 断言登陆后文本内容
        assert login_page.assert_text("assert_page", "login_success_element", "选择您的设备", timeout=10), \
            "页面标题是“选择您的设备”"


        print_success("✅ 邮箱登录成功测试通过")

    except AssertionError as e:
        print_error(f"❌ 断言失败: {e}")
        raise
    except Exception as e:
        print_error(f"❌ 测试执行失败: {e}")
        import traceback
        traceback.print_exc()
        raise

    finally:
        print_info("🛑 自动停止应用...")
        try:
            d.app_stop("ke.fu")
            print_success("✅ 应用已停止")
        except:
            pass



# 定义错误的邮箱密码组合
WRONG_EMAIL_CREDENTIALS = [
    # (邮箱, 密码, 期望的错误信息)
    ("", "wrongpass1", "请输入邮箱"),
    ("bearabbite0411@163.com", "wrongpassword", "密码输入错误"),
    ("test@test.com", "mm7777mm", "邮箱地址不存在或有误"),
    ("bearabbite0411@163.com", "", "请输入密码"),
    ("invalid_email_format", "mm7777mm", "邮箱地址不存在或有误")
]

@pytest.mark.skip(reason="跳过测试邮箱登录失败场景")
@pytest.mark.parametrize("email, password1, expected_error1", WRONG_EMAIL_CREDENTIALS)
def test_email_login_failed(start_app, email, password1, expected_error1):
    """测试邮箱登录失败场景"""
    d = start_app
    print_info(f"🧪 开始执行邮箱登录失败测试: {email}")

    time.sleep(5)

    try:
        login_page = LoginPage(d)

        # 使用错误的邮箱密码
        login_page.email_login(email, password1)

        time.sleep(0.1)

        # 断言登录失败Toast
        assert login_page.assert_text("assert_page", "error_message", expected_error1, timeout=10), \
            f"期望错误信息 '{expected_error1}' 未出现"

        print_success(f"✅ 邮箱登录失败测试通过: {email}")

    except AssertionError as e:
        print_error(f"❌ 断言失败: {e}")
        raise
    except Exception as e:
        print_error(f"❌ 测试执行失败: {e}")
        raise
    finally:
        print_info("🛑 自动停止应用...")
        try:
            d.app_stop("ke.fu")
        except:
            pass