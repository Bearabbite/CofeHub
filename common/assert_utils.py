# common/assert_utils.py
from loguru import logger
from common.basepage import BasePage
import time
from common.log_utils import print_info, print_success, print_error, print_debug

class AssertUtils:
    def __init__(self, driver):
        self.driver = driver
        self.base_page = BasePage(driver)

    def assert_element_exists(self, page_name, element_key, filename="test_app.yaml", timeout=10):
        """
        断言元素存在
        """
        try:
            start_time = time.time()
            while time.time() - start_time < timeout:
                try:
                    element = self.base_page.get_element(page_name, element_key, filename)
                    if element.exists:
                        print_debug(f"✅ 断言成功: 元素 {page_name}.{element_key} 存在")
                        return True
                except:
                    pass
                time.sleep(1)

            print_error(f"❌ 断言失败: 元素 {page_name}.{element_key} 不存在 (超时: {timeout}s)")
            return False
        except Exception as e:
            print_error(f"❌ 断言异常: {e}")
            return False

    def assert_element_not_exists(self, page_name, element_key, filename="test_app.yaml", timeout=5):
        """
        断言元素不存在
        """
        try:
            start_time = time.time()
            while time.time() - start_time < timeout:
                try:
                    element = self.base_page.get_element(page_name, element_key, filename)
                    if not element.exists:
                        print_debug(f"✅ 断言成功: 元素 {page_name}.{element_key} 不存在")
                        return True
                except:
                    print_debug(f"✅ 断言成功: 元素 {page_name}.{element_key} 不存在 (无法定位)")
                    return True
                time.sleep(1)

            print_error(f"❌ 断言失败: 元素 {page_name}.{element_key} 仍然存在 (超时: {timeout}s)")
            return False
        except Exception as e:
            print_error(f"❌ 断言异常: {e}")
            return False

    def assert_element_text(self, page_name, element_key, expected_text, filename="test_app.yaml", timeout=10):
        """
        断言元素的文本内容
        """
        try:
            start_time = time.time()
            while time.time() - start_time < timeout:
                try:
                    element = self.base_page.get_element(page_name, element_key, filename)
                    if element.exists:
                        actual_text = element.get_text()
                        if actual_text == expected_text:
                            print_debug(f"✅ 文本断言成功: '{actual_text}' == '{expected_text}'")
                            return True
                        else:
                            print_debug(f"文本不匹配: '{actual_text}' != '{expected_text}'，继续等待...")
                except Exception as e:
                    print_debug(f"获取文本异常: {e}")
                time.sleep(1)

            print_error(f"❌ 文本断言失败: 期望 '{expected_text}'，实际 '{actual_text}'")
            return False
        except Exception as e:
            print_error(f"❌ 断言异常: {e}")
            return False

    def assert_element_contains_text(self, page_name, element_key, expected_text, filename="test_app.yaml", timeout=10):
        """
        断言元素包含特定文本
        """
        try:
            start_time = time.time()
            while time.time() - start_time < timeout:
                try:
                    element = self.base_page.get_element(page_name, element_key, filename)
                    if element.exists:
                        actual_text = element.get_text()
                        if expected_text in actual_text:
                            print_debug(f"✅ 包含文本断言成功: '{expected_text}' 在 '{actual_text}' 中")
                            return True
                except:
                    pass
                time.sleep(1)

            print_error(f"❌ 包含文本断言失败: '{expected_text}' 不在 '{actual_text}' 中")
            return False
        except Exception as e:
            print_error(f"❌ 断言异常: {e}")
            return False

    def assert_toast_message(self, expected_toast, timeout=3):
        """
        断言Toast消息
        """
        try:
            import uiautomator2 as u2
            toast = self.driver.toast.get_message(timeout, default="")

            if expected_toast in toast:
                print_debug(f"✅ Toast断言成功: '{expected_toast}' 在 '{toast}' 中")
                return True
            else:
                print_error(f"❌ Toast断言失败: 期望包含 '{expected_toast}'，实际 '{toast}'")
                return False
        except Exception as e:
            print_error(f"❌ Toast断言异常: {e}")
            return False

    def assert_current_activity(self, expected_activity, timeout=10):
        """
        断言当前Activity
        """
        try:
            start_time = time.time()
            while time.time() - start_time < timeout:
                current_activity = self.driver.app_current().get('activity', '')
                if expected_activity in current_activity:
                    print_debug(f"✅ Activity断言成功: 期望 '{expected_activity}'，实际 '{current_activity}'")
                    return True
                time.sleep(1)

            print_error(f"❌ Activity断言失败: 期望 '{expected_activity}'，实际 '{current_activity}'")
            return False
        except Exception as e:
            print_error(f"❌ Activity断言异常: {e}")
            return False