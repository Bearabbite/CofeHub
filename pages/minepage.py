import time
from common.basepage import BasePage
from loguru import logger

from common.log_utils import print_info, print_success, print_error, print_debug
class MinePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.page_name = "mine_page"

    # ======================================================
    # 🔥 封装单个操作，以便后续集成操作调用
    # ======================================================

    def click_skip_button(self):
        """点击跳过按钮"""
        return self.click(self.page_name, "mine_skip")

    def click_mine_button(self):
        """点击我的按钮"""
        return self.click(self.page_name, "mine_my")

    #个人资料界面元素操作
    def click_Profile_button(self):
        """点击个人资料按钮"""
        return self.click_by_coordinate(self.page_name, "mine_Profile")


    # 个人资料页面昵称类
    def click_Nickname_button(self):
        """点击个人昵称控件"""
        return self.click(self.page_name, "mine_Nickname")

    def input_Nickname(self, nickname):
        self.set_text(self.page_name, "mine_Nickname_input", nickname)
        print_info(f"输入昵称: {nickname}")
        return self

    def Confirm_input_Nickname(self):
        """点击个人昵称确认按钮"""
        return self.click(self.page_name, "mine_Nickname_input_Confirm")

    def Cancel_input_Nickname(self):
        """点击个人昵称取消按钮"""
        return self.click(self.page_name, "mine_Nickname_input_Cancel")

    # 个人资料页面性别类
    def click_Gender_button(self):
        """点击性别按钮"""
        return self.click_by_coordinate(self.page_name, "mine_Gender")

    def click_Gender_man_button(self):
        """点击性别男按钮"""
        return self.click_by_coordinate(self.page_name, "mine_Gender_man")
    def click_Gender_gril_button(self):
        """点击性别女按钮"""
        return self.click_by_coordinate(self.page_name, "mine_Gender_gilr")

    def click_Gender_Confirm_button(self):
        """点击性别确认按钮"""
        return self.click_by_coordinate(self.page_name, "mine_Gender_Confirm")
    def click_Gender_Cancel_button(self):
        """点击性别取消按钮"""
        return self.click_by_coordinate(self.page_name, "mine_Gender_Cancel")

    # 个人资料页面生日类
    def click_mine_Birth(self):
        """点击出生日期按钮"""
        return self.click_by_coordinate(self.page_name, "mine_Birth")

    # ====================== 出生日期设置（滑动滚轮）======================
    def set_birthday(self, current_year: int, target_year: int, current_month: int, target_month: int, current_day: int, target_day: int):
        """
        设置生日：年-月-日
        示例：set_birthday(2011, 2025, 4, 12, 5, 25)
        """
        print_info(f"🎂 开始设置生日：{target_year}年{target_month}月{target_day}日")

        # 滑动年、月、日（固定次数滑动，你真机可用）
        self.scroll_picker_fixed("year", current_year, target_year)
        self.scroll_picker_fixed("month", current_month, target_month)
        self.scroll_picker_fixed("day", current_day, target_day)

        print_success(f"✅ 生日设置完成：{target_year}-{target_month}-{target_day}")
        return self

    def get_birthday_text(self):
        """获取出生日期控件的文本（从YAML读取坐标，统一管理）"""
        # 方式1：用单点坐标（对应YAML中的 mine_Birth_text）
        text = self.get_text_by_yaml_coordinate(self.page_name, "mine_Birth_text")

        # 方式2：用完整区域坐标（更精准，对应YAML中的 mine_Birth_text_area）
        # text = self.get_text_by_yaml_coordinate(self.page_name, "mine_Birth_text_area")

        if text:
            return text
        # 兜底：用XPath补充（防止坐标失效）
        try:
            element = self.driver.xpath("//android.widget.TextView[matches(@text, '\\d{4}-\\d{2}-\\d{2}')]")
            if element.exists:
                return element.get_text().strip()
        except:
            logger.warning("⚠️ 坐标和XPath都未获取到出生日期文本")
            return ""

    def click_birth_confirm(self):
        """点击生日确定按钮"""
        return self.click_by_coordinate(self.page_name, "birthday_confirm")

    def click_birth_cancel(self):
        """点击生日取消按钮"""
        return self.click_by_coordinate(self.page_name, "birthday_Cancel")

    #个人资料页面身高类
    def click_mine_height(self):
        """点击身高控件"""
        return self.click_by_coordinate(self.page_name, "mine_Height")

    def input_height(self, height):
        self.set_text(self.page_name, "mine_Height_input", height)
        print_info(f"输入身高: {height}")
        return self

    def click_mine_height_confirm(self):
        """确认修改身高"""
        return self.click(self.page_name, "Height_confirm")

    def click_mine_height_Cancel(self):
        """取消修改身高"""
        return self.click(self.page_name, "Height_Cancel")

    # 个人资料页面体重类
    def click_mine_weight(self):
        """点击体重控件"""
        return self.click_by_coordinate(self.page_name, "mine_Weight")

    def input_weight(self, weight):
        self.set_text(self.page_name, "mine_Weight_input", weight)
        print_info(f"输入体重: {weight}")
        return self

    def click_mine_weight_confirm(self):
        """确认修改体重"""
        return self.click(self.page_name, "Weight_confirm")

    def click_mine_weight_Cancel(self):
        """取消修改体重"""
        return self.click(self.page_name, "Weight_Cancel")

    # ======================================================
    # 疾病类型滚轮操作（单个操作）
    # ======================================================
    def click_mine_disease(self):
        """点击疾病类型控件"""
        return self.click_by_coordinate(self.page_name, "mine_Condition")

    def get_disease_text(self):
        """获取疾病类型控件的文本（从YAML读取坐标）"""
        text = self.get_text_by_yaml_coordinate(self.page_name, "mine_Disease_text_area")
        if text:
            return text
        # 兜底：XPath补充
        try:
            element = self.driver.xpath(
                "//android.widget.TextView[contains(@text, '综合症') or contains(@text, 'COPD')]")
            return element.get_text().strip() if element.exists else ""
        except:
            logger.warning("⚠️ 未获取到疾病类型文本")
            return ""

    def set_disease(self, current_disease, target_disease):
        """
        设置疾病类型（适配疾病滚轮重置特性，不影响其他滚轮）
        """
        print_info(f"🩺 开始设置疾病类型 | 页面当前值={current_disease} → 目标值={target_disease}")
        logger.warning(f"⚠️ 疾病滚轮特性：打开后会重置为默认值【睡眠呼吸暂停综合症】")

        yaml_data = self.file_loader.load_yaml("test_app.yaml")
        disease_config = yaml_data[self.page_name]["mine_Disease"]

        # 核心：仅给疾病滚轮传is_reset_initial=True，其他滚轮不传（默认False）
        self.scroll_general_picker(
            pick_type="disease",
            pick_config=disease_config,
            current_text=current_disease,
            target_text=target_disease,
            is_reset_initial=True  # 仅疾病滚轮需要这个参数
        )

        print_success(f"✅ 疾病滚轮滑动完成 | 目标值={target_disease}")
        return self

    def click_disease_confirm(self):
        """点击疾病类型确认按钮"""
        return self.click_by_coordinate(self.page_name, "disease_confirm")

    def click_disease_cancel(self):
        """点击疾病类型取消按钮"""
        return self.click_by_coordinate(self.page_name, "disease_cancel")

    #通用文本滚轮选择方法
    def get_text_by_area(self, area_name):
        """
        通用：获取任意文本控件的文本（从YAML读取坐标）
        :param area_name: YAML 里的 text_area 节点名，例如 mine_Disease_text_area
        """
        text = self.get_text_by_yaml_coordinate(self.page_name, area_name)
        if text:
            return text
        return ""

    def get_general_text(self, area_name, xpath_pattern=None):
        """
        通用：获取任意文本（支持YAML + XPath兜底）
        :param area_name: YAML text area 名称
        :param xpath_pattern: 可选，自定义兜底 XPath，不传则不使用兜底
        """
        # 1. 优先从 YAML 坐标获取
        text = self.get_text_by_area(area_name)
        if text:
            return text

        # 2. 可选：XPath 兜底（自定义规则）
        if xpath_pattern:
            try:
                element = self.driver.xpath(xpath_pattern)
                return element.get_text().strip() if element.exists else ""
            except:
                logger.warning(f"⚠️ 未获取到 {area_name} 文本")
                return ""

        logger.warning(f"⚠️ 未获取到 {area_name} 文本")
        return ""

    def set_general_picker(
            self,
            pick_type,
            yaml_key,
            current_text,
            target_text,
            is_reset_initial=False
    ):
        """
        通用：设置任意滚轮选择器（疾病/性别/年龄/职业等全部复用）
        :param pick_type: 滚轮类型（用于日志/标记），如 disease、gender、age
        :param yaml_key: YAML 里的配置节点，如 mine_Disease
        :param current_text: 当前值
        :param target_text: 目标值
        :param is_reset_initial: 是否需要重置为初始值（仅疾病传 True）
        """
        print_info(f"🔧 开始设置 {pick_type} | 当前值={current_text} → 目标值={target_text}")

        # 加载 YAML 配置
        yaml_data = self.file_loader.load_yaml("test_app.yaml")
        pick_config = yaml_data[self.page_name][yaml_key]

        # 调用通用滚轮方法
        self.scroll_general_picker(
            pick_type=pick_type,
            pick_config=pick_config,
            current_text=current_text,
            target_text=target_text,
            is_reset_initial=is_reset_initial
        )

        print_success(f"✅ {pick_type} 滚轮滑动完成 | 目标值={target_text}")
        return self


    def click_mine_address(self):
        """点击个人资料地址控件按钮"""
        return self.click_by_coordinate(self.page_name, "mine_Address")

    def input_address(self,address):
        self.set_text(self.page_name, "mine_Address_input", address)
        print_info(f"输入地址: {address}")
        return self

    def click_mine_address_confirm(self):
        return self.click(self.page_name, "mine_Address_input_Confirm")

    def click_mine_address_Cancel(self):
        return self.click(self.page_name, "mine_Address_input_Cancel")

    """修改密码类操作封装"""
    def click_mine_password(self):
        """点击修改密码控件按钮"""
        return self.click_by_coordinate(self.page_name, "mine_Change_Password")

    def input_old_password(self,old_password):
        """输入旧密码"""
        self.set_text(self.page_name, "mine_old_Password_input", old_password)
        print_info(f"输入密码: {old_password}")
        return self

    def input_new_password(self,new_password):
        """输入新密码"""
        self.set_text(self.page_name, "mine_new_Password_input", new_password)
        print_info(f"输入密码: {new_password}")
        return self

    def input_again_new_password(self,again_new_password):
        """再次输入新密码"""
        self.set_text(self.page_name, "mine_again_new_Password_input", again_new_password)
        print_info(f"输入密码: {again_new_password}")
        return self

    def click_mine_password_confirm(self):
        """点击确认按钮"""
        return self.click(self.page_name, "mine_Password_Confirm")

    """退出登录类操作封装"""
    def click_mine_login_out_button(self):
        """点击退出登录按钮"""
        return self.click(self.page_name, "mine_Login_Out_button")

    #确认
    def click_mine_login_out_confirm(self):
        """点击确认按钮"""
        return self.click(self.page_name, "mine_Login_Out_Confirm")
    #取消
    def click_mine_login_out_Cancel(self):
        """点击取消按钮"""
        return self.click(self.page_name, "mine_Login_Out_Cancel")

    #系统消息界面元素操作
    def click_Notifications_button(self):
        """点击系统消息按钮"""
        return self.click(self.page_name, "mine_Notifications")

    def click_Back_button(self):
        """点击返回控件"""
        return self.click_by_coordinate(self.page_name, "mine_back")

    """被关注人控件操作封装"""
    def click_Following_button(self):
        """点击被关注人控件"""
        return self.click_by_coordinate(self.page_name, "mine_Following")
    def click_mine_Add_Following_button(self):
        """点击添加被关注人按钮"""
        return self.click_by_coordinate(self.page_name, "mine_Add_Following")
    def input_Following(self,following_id):
        """输入被关注人账号"""
        self.set_text(self.page_name, "mine_Following_input", following_id)
        print_info(f"输入账号: {following_id}")
        return self
    def click_Following_Search_button(self):
        """点击搜索控件"""
        return self.click_by_coordinate(self.page_name, "mine_Following_Search")
    def click_Following_Grant_button(self):
        """点击授权控件"""
        return self.click(self.page_name, "mine_Following_Grant")
    def swipe_Left_Switch(self):
        """左滑操作"""
        return self.swipe_left_switch(self.page_name, "member_item_area")
    def delete_Following(self):
        """点击删除"""
        return self.click_by_coordinate(self.page_name, "mine_Following_Delete")
    def delete_Following_confirm(self):
        """删除后确认"""
        return self.click(self.page_name, "mine_Following_Delete_Confirm")
    def delete_Following_Cancel(self):
        """删除后取消"""
        return self.click(self.page_name, "mine_Following_Delete_Cancel")


    def click_Settings_button(self):
        """点击系统设置控件"""
        return self.click_by_coordinate(self.page_name, "mine_Settings")
    def click_Settings_Language(self):
        """点击语言设置控件"""
        return self.click_by_coordinate(self.page_name, "mine_Setting_Language")
    def click_Settings_Language_confirm(self):
        """语言切换确认"""
        return self.click(self.page_name, "mine_Setting_Language_Confirm")
    def click_Settings_Language_Cancel(self):
        """语言切换取消"""
        return self.click(self.page_name, "mine_Setting_Language_Cancel")

    # ======================================================
    # 🔥 其他需要此方法的用例，更改以下选择方法pick_type="gender",yaml_key="mine_Gender"就可以
    # ======================================================
    def set_Language(self, current_text, target_text):
        """滚轮选择语言（专用版，不使用通用滚轮，避免类型错误）"""
        print_info(f"🔤 开始设置语言 | 当前={current_text} → 目标={target_text}")

        # 加载YAML
        yaml_data = self.file_loader.load_yaml("test_app.yaml")
        pick_config = yaml_data[self.page_name]["mine_Language_Picker"]

        # 调用滑动（专用，不冲突）
        self.scroll_general_picker(
            pick_type="language",
            pick_config=pick_config,
            current_text=current_text,
            target_text=target_text,
            is_reset_initial=False
        )

        print_success(f"✅ 语言滑动完成：{target_text}")
        return self


    def click_Language_Back(self):
        """点击返回控件"""
        return self.click_by_coordinate(self.page_name, "mine_Setting_Language_back")

    def click_Help_button(self):
        """点击使用帮助控件"""
        return self.click_by_coordinate(self.page_name, "mine_Help")

    def click_Video_button(self):
        """点击视频指导按钮"""
        return self.click_by_coordinate(self.page_name, "mine_Video")

    def click_Video_Mini_button(self):
        """点击Mini系列控件按钮"""
        return self.click(self.page_name, "mine_Video_Mini")

    def click_Video_Ventilator_button(self):
        """点击专业型呼吸机控件按钮"""
        return self.click(self.page_name, "mine_Video_Ventilator")

    def click_Video_Equipment_button(self):
        """点击辅品器材控件按钮"""
        return self.click(self.page_name, "mine_Video_Equipment")

    def click_Video_Guide_button(self):
        """点击通用指南控件按钮"""
        return self.click(self.page_name, "mine_Video_Guide")








    def click_About_button(self):
        """点击关于控件"""
        return self.click(self.page_name, "mine_About")



    # ======================================================
    # 封装集成操作，方便调用整体页面操作流程
    # ======================================================
    #修改昵称成功
    def mine_Profile(self, nickname):
        time.sleep(1)
        self.click_skip_button()
        time.sleep(2)
        self.click_mine_button()
        time.sleep(1)
        self.click_Profile_button()
        time.sleep(1)
        self.click_Nickname_button()
        time.sleep(1)
        print_info(f"执行输入昵称操作: username={nickname}")
        self.input_Nickname(nickname)
        time.sleep(1)
        print_info(f"执行确认输入昵称操作: username={nickname}")
        self.Confirm_input_Nickname()
        return self

    # 修改昵称取消
    def mine_Profile_Cancel(self, nickname):
        self.click_Nickname_button()
        time.sleep(1)
        print_info(f"执行输入昵称操作: username={nickname}")
        self.input_Nickname(nickname)
        time.sleep(1)
        print_info(f"执行取消输入昵称操作: username={nickname}")
        self.Cancel_input_Nickname()
        return self

    #修改性别男
    def change_gender_man(self):
        # time.sleep(1)
        # self.click_skip_button()
        # time.sleep(2)
        # self.click_mine_button()
        # time.sleep(1)
        # self.click_Profile_button()
        time.sleep(1)
        time.sleep(1)
        self.click_Gender_button()
        time.sleep(2)
        self.click_Gender_man_button()
        time.sleep(2)
        self.click_Gender_Confirm_button()

    # 修改性别女
    def change_gender_gril(self):
        time.sleep(1)
        self.click_Gender_button()
        time.sleep(2)
        self.click_Gender_gril_button()
        time.sleep(2)
        self.click_Gender_Confirm_button()

    # 修改性别男并取消
    def change_gender_Cancel(self):
        time.sleep(1)
        self.click_Gender_button()
        time.sleep(2)
        self.click_Gender_man_button()
        time.sleep(2)
        self.click_Gender_Cancel_button()

    # 完整业务流程：修改生日（成功）
    def change_birth_success(self, curr_year, target_year, curr_month, target_month, curr_day, target_day):
        # time.sleep(1)
        # self.click_skip_button()
        # time.sleep(2)
        # self.click_mine_button()
        # time.sleep(1)
        # self.click_Profile_button()
        time.sleep(1)
        self.click_mine_Birth()
        time.sleep(1)
        self.set_birthday(curr_year, target_year, curr_month, target_month, curr_day, target_day)
        time.sleep(1)
        self.click_birth_confirm()
        return self

    # 完整业务流程：修改生日（取消）
    def change_birth_cancel(self, curr_year, target_year, curr_month, target_month, curr_day, target_day):
        time.sleep(1)
        self.click_mine_Birth()
        time.sleep(1)
        self.set_birthday(curr_year, target_year, curr_month, target_month, curr_day, target_day)
        time.sleep(1)
        self.click_birth_cancel()
        return self

    # 修改身高成功
    def mine_height_confirm(self, height):
        # time.sleep(1)
        # self.click_skip_button()
        # time.sleep(2)
        # self.click_mine_button()
        # time.sleep(1)
        # self.click_Profile_button()
        time.sleep(2)
        self.click_mine_height()
        time.sleep(2)
        print_info(f"执行输入身高操作: height={height}")
        self.input_height(height)
        time.sleep(2)
        print_info(f"执行确认输入身高操作: height={height}")
        self.click_mine_height_confirm()
        return self

    # 修改身高取消
    def mine_height_Cancel(self, height):
        time.sleep(2)
        self.click_mine_height()
        time.sleep(2)
        print_info(f"执行输入身高操作: height={height}")
        self.input_height(height)
        time.sleep(2)
        print_info(f"执行取消输入身高操作: height={height}")
        self.click_mine_height_Cancel()
        return self

    # 修改体重成功
    def mine_weight_confirm(self, weight):
        # time.sleep(1)
        # self.click_skip_button()
        # time.sleep(2)
        # self.click_mine_button()
        # time.sleep(1)
        # self.click_Profile_button()
        time.sleep(2)
        self.click_mine_weight()
        time.sleep(2)
        print_info(f"执行输入身高操作: weight={weight}")
        self.input_weight(weight)
        time.sleep(2)
        print_info(f"执行确认输入身高操作: weight={weight}")
        self.click_mine_weight_confirm()
        return self

    # 修改身高取消
    def mine_weight_Cancel(self, weight):
        time.sleep(1)
        self.click_mine_weight()
        time.sleep(2)
        print_info(f"执行输入身高操作: username={weight}")
        self.input_weight(weight)
        time.sleep(2)
        print_info(f"执行确认输入身高操作: username={weight}")
        self.click_mine_weight_Cancel()
        return self

    # ======================================================
    # 🔥 新增：疾病类型集成操作
    # ======================================================
    def change_disease_success(self, current_disease, target_disease):
        """完整流程：修改疾病类型（成功）"""
        # time.sleep(1)
        # self.click_skip_button()
        # time.sleep(2)
        # self.click_mine_button()
        # time.sleep(1)
        # self.click_Profile_button()
        time.sleep(2)
        time.sleep(1)
        self.click_mine_disease()
        time.sleep(1)
        self.set_disease(current_disease, target_disease)
        time.sleep(1)
        self.click_disease_confirm()
        print_success(f"✅ 疾病类型修改成功：{target_disease}")
        return self

    def change_disease_cancel(self, current_disease, target_disease):
        """完整流程：修改疾病类型（取消）"""
        time.sleep(1)
        self.click_mine_disease()
        time.sleep(1)
        self.set_disease(current_disease, target_disease)
        time.sleep(1)
        self.click_disease_cancel()
        print_success(f"✅ 取消修改疾病类型：{current_disease}")
        return self

    # 修改地址成功
    def mine_Address_Confirm(self, address):
        # time.sleep(1)
        # self.click_skip_button()
        # time.sleep(2)
        # self.click_mine_button()
        # time.sleep(1)
        # self.click_Profile_button()
        time.sleep(1)
        self.click_mine_address()
        time.sleep(1)
        print_info(f"执行输入地址操作: address={address}")
        self.input_address(address)
        time.sleep(1)
        print_info(f"执行确认输入地址操作: address={address}")
        self.click_mine_address_confirm()
        return self

    # 修改地址取消
    def mine_Address_Cancel(self, address):
        time.sleep(1)
        self.click_mine_address()
        time.sleep(1)
        print_info(f"执行输入地址操作: address={address}")
        self.input_address(address)
        time.sleep(1)
        print_info(f"执行确认输入地址操作: address={address}")
        self.click_mine_address_Cancel()
        return self

    #修改密码成功
    def mine_Password_Confirm(self, old_password, new_password,again_new_password):
        # time.sleep(1)
        # self.click_skip_button()
        # time.sleep(2)
        # self.click_mine_button()
        # time.sleep(1)
        # self.click_Profile_button()
        time.sleep(1)
        self.click_mine_password()
        time.sleep(1)
        print_info(f"执行输入旧密码操作: oldpassword={old_password}")
        self.input_old_password(old_password)
        time.sleep(1)
        print_info(f"执行输入新密码操作: newpassword={new_password}")
        self.input_new_password(new_password)
        time.sleep(1)
        print_info(f"执行二次输入新密码操作: twicepassword={again_new_password}")
        self.input_again_new_password(again_new_password)
        time.sleep(1)
        print_info(f"执行确认操作")
        self.click_mine_password_confirm()
        return self

    def mine_Password_Confirm_fail(self, old_password, new_password,again_new_password):
        # time.sleep(1)
        # self.click_skip_button()
        # time.sleep(2)
        # self.click_mine_button()
        # time.sleep(1)
        # self.click_Profile_button()
        # time.sleep(1)
        # self.click_mine_password()
        # time.sleep(1)
        print_info(f"执行输入旧密码操作: oldpassword={old_password}")
        self.input_old_password(old_password)
        time.sleep(1)
        print_info(f"执行输入新密码操作: newpassword={new_password}")
        self.input_new_password(new_password)
        time.sleep(1)
        print_info(f"执行二次输入新密码操作: twicepassword={again_new_password}")
        self.input_again_new_password(again_new_password)
        time.sleep(1)
        print_info(f"执行确认操作")
        self.click_mine_password_confirm()
        return self

    # 退出登录成功
    def mine_Login_Out_sucess(self):
        # time.sleep(1)
        # self.click_skip_button()
        # time.sleep(2)
        # self.click_mine_button()
        # time.sleep(1)
        # self.click_Profile_button()
        # time.sleep(1)
        print_info(f"执行退出登录操作")
        self.click_mine_login_out_button()
        time.sleep(1)
        assert self.assert_text("assert_page", "tip_text", "温馨提示", timeout=10)
        time.sleep(1)
        assert self.assert_text("assert_page", "tip2_text", "是否退出登录?", timeout=10)
        time.sleep(1)
        print_info(f"执行确认操作")
        self.click_mine_login_out_confirm()
        return self

    # 退出登录取消
    def mine_Login_Out_Cancel(self):
        time.sleep(1)
        self.click_skip_button()
        time.sleep(2)
        self.click_mine_button()
        time.sleep(1)
        self.click_Profile_button()
        time.sleep(1)
        print_info(f"执行退出登录操作")
        self.click_mine_login_out_button()
        time.sleep(1)
        assert self.assert_text("assert_page", "tip_text", "温馨提示", timeout=10)
        time.sleep(1)
        assert self.assert_text("assert_page", "tip2_text", "是否退出登录?", timeout=10)
        time.sleep(1)
        print_info(f"执行确认操作")
        self.click_mine_login_out_Cancel()
        return self


    #添加被关注人
    def mine_Following_sucess(self, following_id):
        # time.sleep(1)
        # self.click_skip_button()
        # time.sleep(2)
        # self.click_mine_button()
        time.sleep(2)
        self.click_Back_button()
        time.sleep(2)
        self.click_Following_button()
        time.sleep(1)
        self.assert_text("assert_page", "mine_Following_tip", "被关注人", timeout=10)
        time.sleep(1)
        self.click_mine_Add_Following_button()
        time.sleep(1)
        self.click_Back_button()
        time.sleep(1)
        self.click_mine_Add_Following_button()
        time.sleep(1)
        self.assert_text("assert_page", "mine_Following_people", "关注人", timeout=10)
        time.sleep(2)
        print_info(f"执行添加被关注人操作: address={following_id}")
        self.input_Following(following_id)
        time.sleep(1)
        self.click_Following_Search_button()
        time.sleep(2)
        self.click_Following_Grant_button()
        return self

    #取消删除被关注人
    def mine_Following_delete_cancel(self):
        # time.sleep(1)
        # self.click_skip_button()
        # time.sleep(2)
        # self.click_mine_button()
        # time.sleep(1)
        # self.click_Following_button()
        time.sleep(1)
        self.assert_text("assert_page", "mine_Following_tip", "被关注人", timeout=10)
        self.swipe_Left_Switch()
        time.sleep(1)
        self.delete_Following()
        time.sleep(1)
        self.assert_text("assert_page", "delete_Following_tip", "温馨提示", timeout=10)
        time.sleep(1)
        self.assert_text("assert_page", "delete_Following_tip2", "是否确认移除该家庭账号？", timeout=10)
        time.sleep(1)
        self.delete_Following_Cancel()
        return self

    #删除被关注人
    def mine_Following_delete_success(self):
        # time.sleep(1)
        # self.click_skip_button()
        # time.sleep(2)
        # self.click_mine_button()
        # time.sleep(1)
        # self.click_Following_button()
        time.sleep(1)
        self.assert_text("assert_page", "mine_Following_tip", "被关注人", timeout=10)
        self.swipe_Left_Switch()
        time.sleep(1)
        self.delete_Following()
        time.sleep(1)
        self.assert_text("assert_page", "delete_Following_tip", "温馨提示", timeout=10)
        time.sleep(1)
        self.assert_text("assert_page", "delete_Following_tip2", "是否确认移除该家庭账号？", timeout=10)
        time.sleep(1)
        self.delete_Following_confirm()
        return self

    #修改系统语言成功
    def mine_Setting_Language(self, current_lang, target_lang):
        # time.sleep(1)
        # self.click_skip_button()
        # time.sleep(2)
        # self.click_mine_button()
        # time.sleep(1)
        # self.click_Settings_button()
        time.sleep(1)
        self.click_Language_Back()
        time.sleep(1)
        self.click_Settings_button()
        time.sleep(2)
        self.assert_text("assert_page", "Language_tip_text", "系统设置", timeout=10)
        time.sleep(1)
        self.assert_text("assert_page", "Language_setting_text", "语言设置", timeout=10)
        time.sleep(1)
        self.click_Settings_Language()
        time.sleep(1)
        self.set_Language(current_lang, target_lang)
        time.sleep(1)
        self.click_Settings_Language_confirm()
        return self

    # 修改系统语言取消
    def mine_Setting_Language_Cancel(self, current_lang, target_lang):
        # time.sleep(1)
        # self.click_skip_button()
        # time.sleep(2)
        # self.click_mine_button()
        # time.sleep(1)
        self.click_Settings_button()
        time.sleep(1)
        self.click_Language_Back()
        time.sleep(1)
        self.click_Settings_button()
        time.sleep(2)
        self.assert_text("assert_page", "Language_tip_text", "系统设置", timeout=10)
        time.sleep(1)
        self.assert_text("assert_page", "Language_setting_text", "语言设置", timeout=10)
        time.sleep(1)
        self.click_Settings_Language()
        time.sleep(1)
        self.set_Language(current_lang, target_lang)
        time.sleep(1)
        self.click_Settings_Language_Cancel()
        return self

    # 使用帮助界面显示测试流程
    def mine_Help_Pages(self):
        # time.sleep(1)
        # self.click_skip_button()
        # time.sleep(2)
        # self.click_mine_button()
        time.sleep(1)
        self.click_Help_button()
        time.sleep(1)
        self.click_Language_Back()
        time.sleep(1)
        self.click_Help_button()

    # 使用帮助界面显示测试流程
    def mine_Help_Pages_back(self):
        time.sleep(1)
        self.click_Language_Back()