# pages/login_page.py
import time
from time import sleep

from common.basepage import BasePage
from loguru import logger
from common.log_utils import print_info, print_success, print_error, print_debug

class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.page_name = "login_page"

    def click_pass_button(self):
        """点击同意授权按钮"""
        return self.click(self.page_name, "pass_anniu")

    def input_username(self, username):
        self.set_text(self.page_name, "username_input", username)
        print_info(f"输入用户名: {username}")
        return self

    def input_password(self, password):
        self.set_text(self.page_name, "password_input", password)
        print_info(f"输入密码: {'*' * len(password)}")
        return self

    def click_privacy_button(self):
        """点击隐私协议按钮"""
        return self.click(self.page_name, "yinsi_anniu")

    # def click_email_privacy_button(self):
    #     """点击隐私协议按钮"""
    #     return self.click(self.page_name, "yinsi_anniu")

    def click_login_button(self):
        """点击登录按钮"""
        return self.click(self.page_name, "denglu_anniu")

    def click_email_login_button(self):
        """点击邮箱登录按钮"""
        return self.click(self.page_name, "email_denglu_anniu")

    def click_qiehuan_button(self):
        """点击登录按钮"""
        return self.click(self.page_name, "close_email_anniu")

    def login(self, username, password):
        time.sleep(1)
        self.click_pass_button()
        time.sleep(2)
        print_info(f"执行登录操作: username={username}")
        self.input_username(username)
        time.sleep(2)
        self.input_password(password)
        time.sleep(2)
        # 3. 点击隐私协议
        self.click_privacy_button()
        time.sleep(1)
        # 4. 点击登录
        self.click_login_button()

        return self

    def email_login(self, username, password):
        time.sleep(1)
        self.click_pass_button()
        time.sleep(1)
        self.click_qiehuan_button()
        time.sleep(2)
        print_info(f"执行登录操作: username={username}")
        self.input_username(username)
        time.sleep(1)
        self.input_password(password)
        time.sleep(1)
        # 3. 点击隐私协议
        self.click_privacy_button()
        time.sleep(1)
        # 4. 点击登录
        self.click_email_login_button()