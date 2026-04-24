import time
from loguru import logger
from uiautomator2.exceptions import AdbBroadcastError
from common.log_utils import print_info, print_success, print_error, print_debug
from common.file_load import FileLoad


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.file_loader = FileLoad()
        print_debug("BasePage初始化完成")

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

            print_debug(f"✅ 定位元素: {page_name}.{element_key}")
            return element
        except Exception as e:
            print_error(f"❌ 定位元素失败: {page_name}.{element_key}, 错误: {str(e)}")
            raise

    def click(self, page_name, element_key, filename="test_app.yaml"):
        """点击元素"""
        element = self.get_element(page_name, element_key, filename)
        element.click()
        print_debug(f"✅ 点击元素: {page_name}.{element_key}")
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
        print_debug(f"✅ 坐标点击: {page_name}.{element_key} → ({x}, {y})")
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
            print_info(f"🧭 方向：向上滑动 | {current_num} → {target_num}")
        else:
            direction = "down"
            print_info(f"🧭 方向：向下滑动 | {current_num} → {target_num}")

        print_info(f"🎯 {pick_type}：需要滑动 {diff} 次")

        for i in range(diff):
            if direction == "up":
                self.driver.swipe(x, BOTTOM_Y, x, TOP_Y+30, 0.2)
            else:
                self.driver.swipe(x, TOP_Y, x, BOTTOM_Y-30, 0.2)

            print_info(f"▶ 第 {i + 1}/{diff} 次滑动")
            time.sleep(0.25)

        print_success(f"✅ {pick_type} 选择完成：{target_num}")
        time.sleep(0.5)

    # slide_utils.py
    import time
    from loguru import logger

    # ==========================
    # 通用滚轮滑动
    # 修改yaml文件配置
    # ==========================
    def scroll_general_picker(self, pick_type, pick_config, current_text, target_text, is_reset_initial=False):
        """
        通用滚轮滑动方法（完全对齐scroll_picker_fixed的滑动参数，兼顾两种场景）
        :param pick_type: 滚轮类型（disease/height/weight等）
        :param pick_config: 滚轮坐标配置
        :param current_text: 预期初始值（页面上的当前值）
        :param target_text: 目标值
        :param is_reset_initial: 是否重置初始值（True=控件打开后重置为索引0，False=保留当前值）
        """
        x = pick_config["x"]
        # 对齐固定滑动方法的Y轴基准值
        TOP_Y = pick_config.get("top_y", 1290)
        BOTTOM_Y = pick_config.get("bottom_y", 1410)

        # 读取选项列表
        try:
            yaml_data = self.file_loader.load_yaml("test_app.yaml")
            options = yaml_data["picker_options"][pick_type]
        except KeyError:
            # 不同滚轮的默认列表（可扩展）
            DEFAULT_OPTIONS = {
                "disease": ["睡眠呼吸暂停综合症", "COPD", "神经肌肉疾病", "肥胖低通气", "心功能不全", "其他"]
                # "height": [f"{i}cm" for i in range(150, 190)],
                # "weight": [f"{i}kg" for i in range(40, 130)]
            }
            options = DEFAULT_OPTIONS.get(pick_type, [])
            logger.warning(f"⚠️ 未从YAML读取{pick_type}选项列表，使用默认列表")

        # 严格校验参数
        current_text = str(current_text).strip()
        target_text = str(target_text).strip()
        if target_text not in options:
            raise ValueError(f"❌ 目标值{target_text}不在{pick_type}选项列表中！列表：{options}")
        if not is_reset_initial and current_text not in options:
            raise ValueError(f"❌ 当前值{current_text}不在{pick_type}选项列表中！列表：{options}")

        # 核心：根据is_reset_initial选择初始索引
        if is_reset_initial:
            start_idx = 0
            start_text = options[start_idx]
            print_info(f"📌 {pick_type}滑动逻辑（重置初始值）：")
            print_info(f"   - 控件打开后默认值：{start_text}（索引{start_idx}）")
            print_info(f"   - 页面预期初始值：{current_text}（仅参考）")
        else:
            start_idx = options.index(current_text)
            start_text = current_text
            print_info(f"📌 {pick_type}滑动逻辑（保留初始值）：")
            print_info(f"   - 控件初始值：{start_text}（索引{start_idx}）")

        target_idx = options.index(target_text)
        diff = abs(target_idx - start_idx)
        print_info(f"   - 目标值：{target_text}（索引{target_idx}）")
        print_info(f"   - 需要滑动次数：{diff}次")

        # 确定滑动方向
        direction = "up" if target_idx > start_idx else "down"
        print_info(f"🧭 滑动方向：{direction}（从{start_text}→{target_text}）")

        # 【核心对齐】完全复用scroll_picker_fixed的滑动参数
        SWIPE_OFFSET = 30  # 和fixed方法的+30/-30完全一致
        SWIPE_DURATION = 0.2  # 滑动时长对齐（0.2秒）
        SLEEP_INTERVAL = 0.25  # 滑动间隔对齐（0.25秒）
        FINAL_WAIT = 0.5  # 最终等待对齐

        # 执行滑动（坐标逻辑完全对齐fixed方法）
        for i in range(diff):
            print_info(f"▶ 第 {i + 1}/{diff} 次滑动 | 方向={direction} | X={x} | 时长={SWIPE_DURATION}秒")
            if direction == "up":
                # 向上滑动：和fixed方法一致 → BOTTOM_Y 到 TOP_Y+30
                self.driver.swipe(x, BOTTOM_Y, x, TOP_Y + SWIPE_OFFSET, SWIPE_DURATION)
            else:
                # 向下滑动：和fixed方法一致 → TOP_Y 到 BOTTOM_Y-30
                self.driver.swipe(x, TOP_Y, x, BOTTOM_Y - SWIPE_OFFSET, SWIPE_DURATION)
            time.sleep(SLEEP_INTERVAL)

        # 滑动后等待稳定（对齐fixed方法的0.5秒）
        time.sleep(FINAL_WAIT)
        print_success(f"✅ {pick_type} 滑动完成：从{start_text}→{target_text}（实际滑了{diff}次）")
        return self
        """
        通用滚轮滑动方法（兼顾两种场景，100%通用）
        :param pick_type: 滚轮类型（disease/height/weight等）
        :param pick_config: 滚轮坐标配置
        :param current_text: 预期初始值（页面上的当前值）
        :param target_text: 目标值
        :param is_reset_initial: 是否重置初始值（True=控件打开后重置为索引0，False=保留当前值）
        """
        x = pick_config["x"]
        TOP_Y = pick_config.get("top_y", 1290)
        BOTTOM_Y = pick_config.get("bottom_y", 1410)

        # 读取选项列表
        try:
            yaml_data = self.file_loader.load_yaml("test_app.yaml")
            options = yaml_data["picker_options"][pick_type]
        except KeyError:
            # 不同滚轮的默认列表（可扩展）
            DEFAULT_OPTIONS = {
                "disease": ["睡眠呼吸暂停综合症", "COPD", "神经肌肉疾病", "肥胖低通气", "心功能不全", "其他"],
                "height": [f"{i}cm" for i in range(150, 190)],
                "weight": [f"{i}kg" for i in range(40, 130)]
            }
            options = DEFAULT_OPTIONS.get(pick_type, [])
            logger.warning(f"⚠️ 未从YAML读取{pick_type}选项列表，使用默认列表")

        # 严格校验参数
        current_text = str(current_text).strip()
        target_text = str(target_text).strip()
        if target_text not in options:
            raise ValueError(f"❌ 目标值{target_text}不在{pick_type}选项列表中！列表：{options}")
        if not is_reset_initial and current_text not in options:
            raise ValueError(f"❌ 当前值{current_text}不在{pick_type}选项列表中！列表：{options}")

        # 【核心：根据is_reset_initial选择初始索引】
        if is_reset_initial:
            # 场景1：控件打开后重置为索引0（疾病滚轮）
            start_idx = 0
            start_text = options[start_idx]
            print_info(f"📌 {pick_type}滑动逻辑（重置初始值）：")
            print_info(f"   - 控件打开后默认值：{start_text}（索引{start_idx}）")
            print_info(f"   - 页面预期初始值：{current_text}（仅参考）")
        else:
            # 场景2：控件打开后保留当前值（身高/体重等通用场景）
            start_idx = options.index(current_text)
            start_text = current_text
            print_info(f"📌 {pick_type}滑动逻辑（保留初始值）：")
            print_info(f"   - 控件初始值：{start_text}（索引{start_idx}）")

        target_idx = options.index(target_text)
        diff = abs(target_idx - start_idx)
        print_info(f"   - 目标值：{target_text}（索引{target_idx}）")
        print_info(f"   - 需要滑动次数：{diff}次")

        # 确定滑动方向
        direction = "up" if target_idx > start_idx else "down"
        print_info(f"🧭 滑动方向：{direction}（从{start_text}→{target_text}）")

        # 通用滑动参数（可按滚轮类型微调）
        swipe_params = {
            "disease": {"offset": 30, "duration": 0.6, "interval": 0.8},
            # "height": {"offset": 50, "duration": 0.3, "interval": 0.3},
            # "weight": {"offset": 50, "duration": 0.3, "interval": 0.3},
            "default": {"offset": 30, "duration": 0.4, "interval": 0.5}
        }
        params = swipe_params.get(pick_type, swipe_params["default"])
        swipe_offset = params["offset"]
        swipe_duration = params["duration"]
        sleep_interval = params["interval"]

        # 执行滑动
        for i in range(diff):
            print_info(f"▶ 第 {i + 1}/{diff} 次滑动 | 方向={direction} | X={x} | 时长={swipe_duration}秒")
            if direction == "up":
                self.driver.swipe(x, BOTTOM_Y, x, TOP_Y - swipe_offset, swipe_duration)
            else:
                self.driver.swipe(x, TOP_Y, x, BOTTOM_Y + swipe_offset, swipe_duration)
            time.sleep(sleep_interval)

        # 滑动后等待稳定
        time.sleep(1.0 if pick_type == "disease" else 0.5)
        print_success(f"✅ {pick_type} 滑动完成：从{start_text}→{target_text}（实际滑了{diff}次）")
        return self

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
            print_error(f"❌ 从YAML读取坐标获取文本失败：{str(e)}")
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
            print_debug(f"✅ 输入并校验成功: 期望『{expect_text}』= 实际『{actual}』")
        else:
            logger.warning(f"⚠️ 输入内容可能未生效: 期望『{expect_text}』≠ 实际『{actual}』")

        if not success:
            print_info("🔄 重试输入一次...")
            element.set_text("")
            time.sleep(0.3)
            element.set_text(expect_text)
            time.sleep(0.8)
            actual_retry = element.text.strip() if element.text else ""
            success_retry = actual_retry == expect_text
            if success_retry:
                print_debug(f"✅ 重试后输入校验成功: 『{expect_text}』")
            else:
                print_error(f"❌ 重试仍不一致: 期望『{expect_text}』≠ 重试后『{actual_retry}』")
            success = success_retry

        return self

    def get_text(self, page_name, element_key, filename="test_app.yaml"):
        try:
            element = self.get_element(page_name, element_key, filename)
            text = element.get_text()
            print_debug(f"✅ 获取文本成功: {page_name}.{element_key} = '{text}'")
            return text.strip() if isinstance(text, str) else str(text)
        except Exception as e:
            print_error(f"❌ 获取文本失败: {page_name}.{element_key}, 错误: {str(e)}")
            raise


    def wait(self, seconds=1):
        time.sleep(seconds)
        print_debug(f"等待 {seconds} 秒")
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