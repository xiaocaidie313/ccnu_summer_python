"""
作业Demo：简易文本摘要提取
功能：提取一段文字里的关键短句，生成简短摘要
"""

def simple_summary(text: str, sentence_count=2):
    # 按句号、问号分割句子
    sentences = [s.strip() for s in text.replace("！", "。").replace("？", "。").split("。") if s.strip()]
    if len(sentences) <= sentence_count:
        return "。".join(sentences)
    # 简单策略：取开头 + 结尾两句做摘要
    summary_list = sentences[:1] + sentences[-1:]
    return "。".join(summary_list) + "。"


if __name__ == "__main__":
    print("=====简易文本摘要工具=====")
    content = """函数奇偶性是高中函数重要的性质，判断奇偶性首先要看定义域是否关于原点对称。
如果对于定义域内任意x，都满足f(-x)=f(x)，函数就是偶函数，图像关于y轴对称。
如果满足f(-x) = -f(x)，函数就是奇函数，图像关于原点中心对称。利用奇偶性可以简化求值、画图问题。"""

    result = simple_summary(content)
    print("\n原文：")
    print(content)
    print("\n自动摘要：")
    print(result)

    # 交互输入
    print("\n--------自定义文本测试--------")
    user_text = input("请粘贴一段文字：")
    print("生成摘要：", simple_summary(user_text))
