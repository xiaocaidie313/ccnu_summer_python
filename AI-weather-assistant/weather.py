"""
天气查询模块

功能：
1. 根据城市名称查询天气
2. 返回温度、天气、湿度、风速等信息
"""


import requests



def get_weather(city):

    """
    查询指定城市天气

    参数：
        city: 城市名称

    返回：
        天气信息字典
    """


    # wttr.in免费天气接口

    url = f"https://wttr.in/{city}?format=j1"



    try:


        # 请求天气数据

        response = requests.get(

            url,

            timeout=10

        )


        # 转换为json

        data = response.json()



        # 获取当前天气

        current = data["current_condition"][0]



        # 整理天气信息

        weather_info = {


            "城市":

            city,



            "温度":

            current["temp_C"] + "℃",



            "天气":

            current["weatherDesc"][0]["value"],



            "湿度":

            current["humidity"] + "%",



            "风速":

            current["windspeedKmph"] + " km/h"

        }



        return weather_info




    except Exception as e:


        print(
            "天气查询失败：",
            e
        )


        return None