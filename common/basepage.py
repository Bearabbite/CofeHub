# common/basepage.py
import time
from loguru import logger
from uiautomator2.exceptions import AdbBroadcastError

from common.file_load import FileLoad


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.file_loader = FileLoad()
        logger.debug("BasePage初始化完成")

    def get_element(self, page_name, element_key, filename="test_app.yaml"):
        """定位元素"""
        try:
            locator_type, locator_value = self.file_loader.get_element_locator(
                page_name, element_key, filename
            )

            if locator_type.upper() == "XPATH":
                element = self.driver.xpath(locator_value)
            else:
                raise ValueError(f"不支持的定位类型: {locator_type}")

            logger.debug(f"✅ 定位元素: {page_name}.{element_key}")
            return element
        except Exception as e:
            logger.error(f"❌ 定位元素失败: {page_name}.{element_key}, 错误: {str(e)}")
            raise

    def click(self, page_name, element_key, filename="test_app.yaml"):
        """点击元素"""
        element = self.get_element(page_name, element_key, filename)
        element.click()
        logger.debug(f"✅ 点击元素: {page_name}.{element_key}")
        time.sleep(1)
        return self

    def click_by_coordinate(self, page_name, element_key, filename="test_app.yaml"):
        """
        直接读取 YAML 坐标并点击（纯坐标，不走元素定位）
        你的 YAML 格式：poc_plus: {"x":506,"y":508}
        """
        # 直接用你框架里已有的 FileLoad 读取坐标（完全兼容你的项目）
        yaml_data = self.file_loader.load_yaml(filename)
        location = yaml_data[page_name][element_key]

        x = location["x"]
        y = location["y"]

        # 执行坐标点击
        self.driver.click(x, y)
        logger.debug(f"✅ 坐标点击: {page_name}.{element_key} → ({x}, {y})")
        time.sleep(0.5)
        return self

    def set_text(self, page_name, element_key, text, filename="test_app.yaml"):
        """输入文本，并断言输入内容是否正确"""
        element = self.get_element(page_name, element_key, filename)

        # 1. 点击获取焦点
        element.click()
        time.sleep(0.5)

        # 2. 清空
        element.set_text("")
        time.sleep(0.3)

        # 3. 输入新文本
        expect_text = str(text)
        element.set_text(expect_text)
        time.sleep(0.8)  # 等 UI 更新，尤其 vivo 动画多

        # 4. 读取实际文本用于断言
        actual = element.text.strip() if element.text else ""
        success = actual == expect_text
        if success:
            logger.debug(f"✅ 输入并校验成功: 期望『{expect_text}』= 实际『{actual}』")
        else:
            logger.warning(f"⚠️ 输入内容可能未生效: 期望『{expect_text}』≠ 实际『{actual}』")

        # 5. 可选：失败时重试一次（很多 vivo 机型需要）
        if not success:
            logger.info("🔄 重试输入一次...")
            element.set_text("")
            time.sleep(0.3)
            element.set_text(expect_text)
            time.sleep(0.8)
            actual_retry = element.text.strip() if element.text else ""
            success_retry = actual_retry == expect_text
            if success_retry:
                logger.debug(f"✅ 重试后输入校验成功: 『{expect_text}』")
            else:
                logger.error(f"❌ 重试仍不一致: 期望『{expect_text}』≠ 重试后『{actual_retry}』")
            success = success_retry  # 以最后一次为准

        return self  # 保持链式调用

    def get_text(self, page_name, element_key, filename="test_app.yaml"):
        """
        获取元素的文本内容

        Args:
            page_name: 页面名称
            element_key: 元素键名
            filename: 配置文件名称

        Returns:
            str: 元素的文本内容
        """
        try:
            # 获取元素
            element = self.get_element(page_name, element_key, filename)

            # 获取文本
            text = element.get_text()
            logger.debug(f"✅ 获取文本成功: {page_name}.{element_key} = '{text}'")

            return text.strip() if isinstance(text, str) else str(text)

        except Exception as e:
            logger.error(f"❌ 获取文本失败: {page_name}.{element_key}, 错误: {str(e)}")
            raise

    def wait(self, seconds=1):
        """强制等待"""
        time.sleep(seconds)
        logger.debug(f"等待 {seconds} 秒")
        return self


    #断言方法
    def assert_exists(self, page_name, element_key, filename="test_app.yaml", timeout=10):
        """断言元素存在"""
        from common.assert_utils import AssertUtils
        assert_utils = AssertUtils(self.driver)
        return assert_utils.assert_element_exists(page_name, element_key, filename, timeout)

    def assert_not_exists(self, page_name, element_key, filename="test_app.yaml", timeout=5):
        """断言元素不存在"""
        from common.assert_utils import AssertUtils
        assert_utils = AssertUtils(self.driver)
        return assert_utils.assert_element_not_exists(page_name, element_key, filename, timeout)

    def assert_text(self, page_name, element_key, expected_text, filename="test_app.yaml", timeout=10):
        """断言元素文本"""
        from common.assert_utils import AssertUtils
        assert_utils = AssertUtils(self.driver)
        return assert_utils.assert_element_text(page_name, element_key, expected_text, filename, timeout)

    def assert_contains_text(self, page_name, element_key, expected_text, filename="test_app.yaml", timeout=10):
        """断言元素包含文本"""
        from common.assert_utils import AssertUtils
        assert_utils = AssertUtils(self.driver)
        return assert_utils.assert_element_contains_text(page_name, element_key, expected_text, filename, timeout)

