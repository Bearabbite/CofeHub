import time
import uiautomator2 as u2
from loguru import logger

DEVICE_SERIAL = "10AECY00PJ008K9"

# 你的坐标（完全不变）
TOP_Y = 1290
BOTTOM_Y = 1410

PICKER_CONFIG = {
    "year":  {"x": 120, "min_y": 1340, "max_y": 1420},
    "month": {"x": 360, "min_y": 1340, "max_y": 1420},
    "day":   {"x": 600, "min_y": 1340, "max_y": 1420},
}

# 正常滑动
def _swipe_dir(d, x, direction):
    if direction == "up":
        d.swipe(x, BOTTOM_Y, x, TOP_Y+30, 0.2)
    else:
        d.swipe(x, TOP_Y, x, BOTTOM_Y-30, 0.2)

# ==============================================
# 🔥 终极方案：不查找文字，纯滑动选择（你这种机型唯一能用）
# ==============================================
def scroll_picker(d, pick_type, target_value, current_value):
    cfg = PICKER_CONFIG[pick_type]
    x = cfg["x"]

    target_num = int(target_value)
    current_num = int(current_value)

    logger.info(f"========================================")
    logger.info(f"🎯 选择 {pick_type} | 当前: {current_num} → 目标: {target_num}")
    logger.info(f"========================================")

    # 计算需要滑动多少次
    diff = abs(target_num - current_num)

    # 判断方向
    if target_num < current_num:
        direction = "down"
        logger.info("🧭 方向：向下滑动")
    else:
        direction = "up"
        logger.info("🧭 方向：向上滑动")

    logger.info(f"🔢 需要滑动 {diff} 次")

    # 直接滑动固定次数
    for i in range(diff):
        logger.info(f"▶ 第 {i+1}/{diff} 次滑动")
        _swipe_dir(d, x, direction)
        time.sleep(0.2)

    logger.success(f"✅ 选择完成：{target_num}")
    time.sleep(0.5)

# ==============================================
# 运行（你只需要填写 当前是几 → 目标是几）
# ==============================================
if __name__ == "__main__":
    d = u2.connect(DEVICE_SERIAL)

    # ==========================
    # 重要：你自己看屏幕填！
    # 当前年份是几 → 目标年份是几
    # ==========================
    scroll_picker(
        d,
        pick_type="year",
        current_value=2011,  # 👈 看屏幕！现在高亮的年份是多少就填多少
        target_value=2025    # 👈 你想要的年份
    )