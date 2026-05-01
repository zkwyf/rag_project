
import requests
from env.serect import DEEPSEEK_API_KEY
'''
curl https://api.deepseek.com/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${DEEPSEEK_API_KEY}" \
  -d '{
        "model": "deepseek-chat",
        "messages": [
          {"role": "system", "content": "You are a helpful assistant."},
          {"role": "user", "content": "Hello!"}
        ],
        "stream": false
      }'
'''

url = 'https://api.deepseek.com/chat/completions'
header = {'Content-Type': 'application/json',
          'Authorization': f'Bearer {DEEPSEEK_API_KEY}'}
d = {
        "model": "deepseek-chat",
        "messages": [
          {"role": "system", "content": "你是一个说中文的助手"},
          {"role": "user", "content": "你好"}
        ],
        "stream": False
      }


r = requests.post(url,headers= header,json=d)
print(r.json()['choices'][0]['message']['content'])