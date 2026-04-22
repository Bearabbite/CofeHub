import os
import sys

sys.path.append(os.path.dirname(__file__))

import time
import uiautomator2 as u2
from loguru import logger

logger.remove()
logger.add(sys.stdout, format="{time:HH:mm:ss} | {level} | {message}", level="DEBUG")


def debug_login():
    serial = "10AECY00PJ008K9"
    app_package = "ke.fu"

    logger.info(f"🔗 连接设备 {serial}")
    d = u2.connect(serial)
    logger.success(f"✅ 设备连接成功")

    # ======================================
    # 核心：清空App → 强制启动 → 跳过所有页面
    # ======================================
    d.app_clear(app_package)  # 清空数据（必加，保证每次都是首次启动）
    time.sleep(1)

    # ✅ 关键代码：直接跳过登录、广告、隐私弹窗，进入主页
    d.app_start(
        app_package,
        stop=True,  # 停止旧进程
        use_monkey=True  # 模拟系统直接启动，跳过登录页
    )

    logger.info("🚀 App 已直接进入主页！")
    time.sleep(5)

    # ==========================
    # 下面你可以写你要执行的逻辑
    # ==========================
    # 示例：点击「我的」tab（你原来的逻辑）
    try:
        d.xpath('(//*[@resource-id="ke.fu:id/tabIV"])[4]').click()
        logger.success("✅ 点击我的页面")
    except:
        logger.warning("⚠️ 未找到我的tab")

    # 你后面的业务逻辑继续写...


if __name__ == "__main__":
    debug_login()