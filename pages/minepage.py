import time
from common.basepage import BasePage
from loguru import logger


class MinePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.page_name = "mine_page"

    def click_skip_button(self):
        """点击跳过按钮"""
        return self.click(self.page_name, "mine_skip")

    def click_mine_button(self):
        """点击我的按钮"""
        return self.click(self.page_name, "mine_my")

#个人资料界面元素操作
    def click_Profile_button(self):
        """点击个人资料按钮"""
        return self.click(self.page_name, "mine_Profile")

    def click_Nickname_button(self):
        """点击个人昵称控件"""
        return self.click(self.page_name, "mine_Nickname")

    def input_Nickname(self, nickname):
        self.set_text(self.page_name, "mine_Nickname_input", nickname)
        logger.info(f"输入昵称: {nickname}")
        return self

    def Confirm_input_Nickname(self):
        """点击个人昵称确认按钮"""
        return self.click(self.page_name, "mine_Nickname_input_Confirm")

    def Cancel_input_Nickname(self):
        """点击个人昵称取消按钮"""
        return self.click(self.page_name, "mine_Nickname_input_Cancel")

    def click_Gender_button(self):
        """点击性别按钮"""
        return self.click(self.page_name, "mine_Gender")

    def click_Gender_man_button(self):
        """点击性别男按钮"""
        return self.click(self.page_name, "mine_Gender_man")
    def click_Gender_gril_button(self):
        """点击性别女按钮"""
        return self.click(self.page_name, "mine_Gender_gilr")

    def click_Gender_Confirm_button(self):
        """点击性别确认按钮"""
        return self.click(self.page_name, "mine_Gender_Confirm")
    def click_Gender_Cancel_button(self):
        """点击性别取消按钮"""
        return self.click(self.page_name, "mine_Gender_Cancel")


    def click_mine_Birth(self):
        """点击出生日期按钮"""
        return self.click(self.page_name, "mine_Birth")



    #系统消息界面元素操作
    def click_Notifications_button(self):
        """点击系统消息按钮"""
        return self.click(self.page_name, "mine_Notifications")

    def click_Following_button(self):
        """点击被关注人控件"""
        return self.click(self.page_name, "mine_Following")

    def click_Settings_button(self):
        """点击系统设置控件"""
        return self.click(self.page_name, "mine_Settings")

    def click_Help_button(self):
        """点击使用帮助控件"""
        return self.click(self.page_name, "mine_Help")

    def click_Video_button(self):
        """点击视频指导控件"""
        return self.click(self.page_name, "mine_Video")

    def click_About_button(self):
        """点击关于控件"""
        return self.click(self.page_name, "mine_About")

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
        logger.info(f"执行输入昵称操作: username={nickname}")
        self.input_Nickname(nickname)
        time.sleep(1)
        logger.info(f"执行确认输入昵称操作: username={nickname}")
        self.Confirm_input_Nickname()
        return self

    # 修改昵称失败
    def mine_Profile_Cancel(self, nickname):
        self.click_Nickname_button()
        time.sleep(1)
        logger.info(f"执行输入昵称操作: username={nickname}")
        self.input_Nickname(nickname)
        time.sleep(1)
        logger.info(f"执行确认输入昵称操作: username={nickname}")
        self.Cancel_input_Nickname()
        return self

    #修改性别男
    def change_gender_man(self):
        time.sleep(1)
        self.click_skip_button()
        time.sleep(2)
        self.click_mine_button()
        time.sleep(1)
        self.click_Profile_button()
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