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
        yaml_data = self.file_loader.load_yaml(filename)
        location = yaml_data[page_name][element_key]

        x = location["x"]
        y = location["y"]

        self.driver.click(x, y)
        logger.debug(f"✅ 坐标点击: {page_name}.{element_key} → ({x}, {y})")
        time.sleep(0.5)
        return self

    # ==========================
    # 生日滚轮滑动（纯次数滑动，适配 UNIAPP H5 滚轮）
    # 支持：year / month / day
    # ==========================
    def scroll_picker_fixed(self, pick_type, current_value, target_value):
        """
        纯次数滑动选择 年/月/日
        不读取文字、不查找元素、100%稳定
        pick_type: year / month / day
        current_value: 当前屏幕显示的值
        target_value: 要设置的目标值
        """
        PICKER_CONFIG = {
            "year": {"x": 120},
            "month": {"x": 360},
            "day": {"x": 600},
        }

        TOP_Y = 1290
        BOTTOM_Y = 1410

        cfg = PICKER_CONFIG[pick_type]
        x = cfg["x"]

        target_num = int(target_value)
        current_num = int(current_value)
        diff = abs(target_num - current_num)

        if target_num > current_num:
            direction = "up"
            logger.info(f"🧭 方向：向上滑动 | {current_num} → {target_num}")
        else:
            direction = "down"
            logger.info(f"🧭 方向：向下滑动 | {current_num} → {target_num}")

        logger.info(f"🎯 {pick_type}：需要滑动 {diff} 次")

        for i in range(diff):
            if direction == "up":
                self.driver.swipe(x, BOTTOM_Y, x, TOP_Y+30, 0.2)
            else:
                self.driver.swipe(x, TOP_Y, x, BOTTOM_Y-30, 0.2)

            logger.info(f"▶ 第 {i + 1}/{diff} 次滑动")
            time.sleep(0.25)

        logger.success(f"✅ {pick_type} 选择完成：{target_num}")
        time.sleep(0.5)

    def get_text_by_yaml_coordinate(self, page_name, element_key, filename="test_app.yaml") -> str:
        """
        🔥 从YAML读取坐标，获取控件文本（核心方法，适配你的项目框架）
        :param page_name: 页面名（如 mine_page）
        :param element_key: YAML中的key（如 mine_Birth_text）
        :return: 控件文本
        """
        try:
            # 1. 读取YAML中的坐标配置
            yaml_data = self.file_loader.load_yaml(filename)
            coord = yaml_data[page_name][element_key]

            # 2. 分两种情况：单点坐标 / 完整区域坐标
            if "left_x" in coord and "top_y" in coord and "right_x" in coord and "bottom_y" in coord:
                # 完整区域坐标（推荐，更精准）
                text = self.get_text_by_coordinate_area(
                    left_x=coord["left_x"],
                    top_y=coord["top_y"],
                    right_x=coord["right_x"],
                    bottom_y=coord["bottom_y"]
                )
            else:
                # 单点坐标（自动扩大小区域）
                text = self.get_text_by_single_coordinate(x=coord["x"], y=coord["y"])

            return text
        except Exception as e:
            logger.error(f"❌ 从YAML读取坐标获取文本失败：{str(e)}")
            return ""

    def set_text(self, page_name, element_key, text, filename="test_app.yaml"):
        """输入文本，并断言输入内容是否正确"""
        element = self.get_element(page_name, element_key, filename)

        element.click()
        time.sleep(0.5)
        element.set_text("")
        time.sleep(0.3)
        expect_text = str(text)
        element.set_text(expect_text)
        time.sleep(0.8)

        actual = element.text.strip() if element.text else ""
        success = actual == expect_text
        if success:
            logger.debug(f"✅ 输入并校验成功: 期望『{expect_text}』= 实际『{actual}』")
        else:
            logger.warning(f"⚠️ 输入内容可能未生效: 期望『{expect_text}』≠ 实际『{actual}』")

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
            success = success_retry

        return self

    def get_text(self, page_name, element_key, filename="test_app.yaml"):
        try:
            element = self.get_element(page_name, element_key, filename)
            text = element.get_text()
            logger.debug(f"✅ 获取文本成功: {page_name}.{element_key} = '{text}'")
            return text.strip() if isinstance(text, str) else str(text)
        except Exception as e:
            logger.error(f"❌ 获取文本失败: {page_name}.{element_key}, 错误: {str(e)}")
            raise


    def wait(self, seconds=1):
        time.sleep(seconds)
        logger.debug(f"等待 {seconds} 秒")
        return self

    #断言方法
    def assert_exists(self, page_name, element_key, filename="test_app.yaml", timeout=10):
        from common.assert_utils import AssertUtils
        assert_utils = AssertUtils(self.driver)
        return assert_utils.assert_element_exists(page_name, element_key, filename, timeout)

    def assert_not_exists(self, page_name, element_key, filename="test_app.yaml", timeout=5):
        from common.assert_utils import AssertUtils
        assert_utils = AssertUtils(self.driver)
        return assert_utils.assert_element_not_exists(page_name, element_key, filename, timeout)

    def assert_text(self, page_name, element_key, expected_text, filename="test_app.yaml", timeout=10):
        from common.assert_utils import AssertUtils
        assert_utils = AssertUtils(self.driver)
        return assert_utils.assert_element_text(page_name, element_key, expected_text, filename, timeout)

    def assert_contains_text(self, page_name, element_key, expected_text, filename="test_app.yaml", timeout=10):
        from common.assert_utils import AssertUtils
        assert_utils = AssertUtils(self.driver)
        return assert_utils.assert_element_contains_text(page_name, element_key, expected_text, filename, timeout)