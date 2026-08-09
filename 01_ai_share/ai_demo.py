# 简易连续求和统计工具
print("=== 简易数字累加器 ===")
print("输入数字累加，输入 'q' 结束并显示结果")

total = 0   # 存储累加总和
count = 0   # 统计有效数字个数

while True:  # 无限循环，直到break退出
    user_input = input(f"请输入第 {count + 1} 个数字（或输入q结束）：")
    
    # 判断是否输入q（大小写都识别），退出循环
    if user_input.lower() == 'q':
        break
    
    try:
        num = float(user_input)  # 转为浮点数，支持小数
        total += num
        count += 1
        print(f"当前总和：{total}，已输入个数：{count}")
    except ValueError:
        # 转数字失败，捕获异常，提示重新输入
        print("提示：输入无效，请重新输入数字或 'q' 结束")

# 循环结束后输出最终统计
if count > 0:
    print(f"\n最终结果：总和 = {total}，平均数 = {total / count:.2f}")
else:
    print("您还没有输入任何有效数字。")
