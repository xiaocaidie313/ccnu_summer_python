"""
AI天气建议模块

根据天气信息生成智能建议
"""


def generate_advice(weather):


    temperature = int(
        weather["温度"].replace("℃", "")
    )


    advice = ""



    if temperature >= 30:

        advice += (
            "当前天气炎热，"
            "建议穿短袖等轻薄衣物。\n"
        )


    elif temperature <= 10:

        advice += (
            "当前天气寒冷，"
            "建议增加衣物注意保暖。\n"
        )


    else:

        advice += (
            "当前温度舒适，"
            "正常穿衣即可。\n"
        )



    weather_text = weather["天气"]



    if (
        "rain" in weather_text.lower()
        or
        "雨" in weather_text
    ):

        advice += (
            "今天可能有降雨，"
            "建议携带雨具。\n"
        )


    else:

        advice += (
            "天气情况良好，"
            "适合外出活动。\n"
        )



    advice += (
        "出行前建议关注天气变化，"
        "合理安排时间。"
    )


    return advice