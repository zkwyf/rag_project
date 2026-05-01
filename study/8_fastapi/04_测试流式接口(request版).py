import requests

url = 'http://127.0.0.1:8000/chat'

r = requests.get( url,stream=True)

# 流式打印
for chunk in r:
    print(chunk.decode('utf-8'), end="")