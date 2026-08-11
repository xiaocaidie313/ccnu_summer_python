import requests

def demo_get():
    """GET 请求，获取数据"""
    url = "https://httpbin.org/get"  # 公共测试接口
    params = {
        "name": "test",
        "age": 20
    }
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }

    try:
        resp = requests.get(url, params=params, headers=headers, timeout=5)
        resp.raise_for_status()
        print("=== GET响应状态码 ===", resp.status_code)
        print("=== GET返回json数据 ===")
        print(resp.json())

    except requests.exceptions.RequestException as e:
        print(f"GET请求出错：{e}")


def demo_post_json():
    """POST 请求，提交json格式数据"""
    url = "https://httpbin.org/post"
    headers = {
        "User-Agent": "Mozilla/5.0",
        "Content-Type": "application/json"
    }
    post_data = {
        "username": "zhangsan",
        "password": "123456"
    }

    try:
        resp = requests.post(url, json=post_data, headers=headers, timeout=5)
        resp.raise_for_status()
        print("\n=== POST(json)响应状态码 ===", resp.status_code)
        print(resp.json())

    except requests.exceptions.RequestException as e:
        print(f"POST请求出错：{e}")


if __name__ == "__main__":
    demo_get()
    demo_post_json()