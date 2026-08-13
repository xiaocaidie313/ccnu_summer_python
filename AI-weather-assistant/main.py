"""
AI天气查询助手

功能：
1. 输入城市名称
2. 查询实时天气
3. 根据天气生成智能建议
"""


from weather import get_weather
from ai_advice import generate_advice




def main():

    print("=" * 40)
    print("        AI天气查询助手")
    print("=" * 40)


    # 输入城市

    city = input("请输入城市名称：")


    print("\n正在查询天气，请稍等...\n")



    # 调用 weather.py

    weather = get_weather(city)



    # 判断是否查询成功

    if weather is None:

        print("天气查询失败，请检查城市名称")

        return



    print("当前天气信息：")

    print("-" * 30)



    for key, value in weather.items():

        print(f"{key}: {value}")



    print("-" * 30)



    print("\n正在生成AI天气建议...\n")



    # 调用 ai_advice.py

    advice = generate_advice(weather)



    print("AI建议：")

    print("-" * 30)

    print(advice)

    print("-" * 30)



if __name__ == "__main__":

    main()