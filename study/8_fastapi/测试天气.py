import requests


# 接口文档: http://180.184.30.20:9002/weather

url = 'http://180.184.30.20:9002/weather'

r = requests.post(url,json={"city":"重庆"})

print(r.json())