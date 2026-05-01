import requests


# request测试get请求

def try_get_hello1(name):
    url = f'http://127.0.0.1:8000/api/hello/{name}'
    response = requests.get(url=url)
    print(response)
    print(response.content) #  返回bytes
    print(response.text) # 返回str
    print(response.json()) # 返回json

def try_get_hello2(name):
    url = f'http://127.0.0.1:8000/api/hello2/?name={name}'
    response = requests.get(url=url)
    print(response)
    print(response.content) #  返回bytes
    print(response.text) # 返回str
    print(response.json()) # 返回json

# 测试post请求
def try_post_hello():
    url = f'http://127.0.0.1:8001/chat'
    d = {
        "query": "萨达萨ssss达萨达",
        "session_id": "sss"
    }
    res = requests.post(url=url,json=d)
    print(res.text)
    print(res.json())

if __name__ == '__main__':
    #try_post_hello()
    r = requests.get('https://www.baidu.com')
    print(r.text)