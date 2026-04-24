import time
from common.basepage import BasePage
from loguru import logger
from common.log_utils import print_info, print_success, print_error, print_debug

class PocPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.page_name = "poc_page"

    def click_skip_button(self):
        """点击跳过按钮"""
        return self.click(self.page_name, "poc_skip")

    def click_device_add_button(self):
        return self.click(self.page_name, "device_add")

    def click_device_add_device_button(self):
        return self.click(self.page_name, "device_add_device")

    def click_plus_button(self):
        return self.click_by_coordinate(self.page_name, "poc_plus")

    def click_plus_button2(self):
        return self.click_by_coordinate(self.page_name, "poc_plus2")

    def click_minus_button(self):
        return self.click_by_coordinate(self.page_name, "poc_minus")

    def click_minus_button2(self):
        return self.click_by_coordinate(self.page_name, "poc_minus2")

    def click_sos_button(self):
        return self.click(self.page_name, "poc_sos")

    def click_voice_button(self):
        return self.click(self.page_name, "poc_voice")

    def poc_start(self):
        time.sleep(1)
        self.click_skip_button()
        time.sleep(1)
        self.click_device_add_button()
        time.sleep(1)
        self.click_device_add_device_button()

        # ===================== 在这里暂停 =====================
        print_info("\n" + "=" * 50)
        print_info("🔴 程序已暂停！请你现在 **手动连接蓝牙设备**")
        print_info("🟢 蓝牙连接成功后，请在控制台输入 **开始** 并按回车")
        print_info("=" * 50 + "\n")

        # 等待输入 开始
        while True:
            user_input = input("请输入：")
            if user_input.strip() == "开始":
                print_info("✅ 输入正确，继续执行后续代码...\n")
                break

        # ======================================================
        # 开始加减循环（随时按回车停止）
        import threading

        # 使用 self. 定义变量，解决作用域问题
        self.stop_loop = False

        def wait_for_stop():
            input("\n⚠️  按【回车】立即停止加减循环...\n")
            self.stop_loop = True

        # 启动监听线程
        t = threading.Thread(target=wait_for_stop, daemon=True)
        t.start()

        # 循环执行加减
        while True:
            # 手动停止信号
            if self.stop_loop:
                print_info("\n🛑 加减循环已手动停止")
                break


            # 交替点击 减、加
            self.click_minus_button2()
            time.sleep(0.5)

            self.click_minus_button()
            time.sleep(0.5)

            self.click_plus_button()
            time.sleep(0.5)

            self.click_sos_button()
            time.sleep(0.5)

            self.click_voice_button()
            time.sleep(0.5)