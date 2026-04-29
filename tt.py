# 定义密码列表（保留你提供的原始数据，修正new/again列表中缺失的逗号）
old_password = ["mm7777mmmm", "m7777mmmm", "m7777mmmm", "m7777mmmm", "m7777mmmm", ]
new_password = ["mm7777mmmm", "m7777mmmm", "m7777mmmm", "7777mmmm", "mm7777mmmm", ]  # 修正：补充第4个元素后的逗号
again_new_password = ["mm7777mmmm", "mm7777mmmm", "m7777mmmm", "7777mmmm", "mm7777mmmm", ]  # 修正：补充第4个元素后的逗号

# 循环取值：按顺序遍历，每次取三个列表对应索引的元素
# 方法1：用range遍历索引（推荐，适配所有Python版本，逻辑清晰）
for i in range(len(old_password)):
    # 每次循环取对应索引的密码，一一对应
    current_old = old_password[i]
    current_new = new_password[i]
    current_again = again_new_password[i]

    # 此处可添加你的业务逻辑（比如密码修改操作、断言等）
    print(f"循环第{i + 1}次：")
    print(f"  old_password = {current_old}")
    print(f"  new_password = {current_new}")
    print(f"  again_new_password = {current_again}")
    print("-" * 50)  # 分隔线，便于查看日志

# 方法2：用zip函数（简洁，需确保三个列表长度一致）
# for current_old, current_new, current_again in zip(old_password, new_password, again_new_password):
#     print(f"old_password = {current_old}, new_password = {current_new}, again_new_password = {current_again}")
#     # 此处添加业务逻辑