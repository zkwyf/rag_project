from conn.llms import get_silicon
import requests
from langgraph.prebuilt import create_react_agent
from env import langsmith_env
import os
os.environ["LANGCHAIN_PROJECT"] = "frontend-generator-fastapi"

# 1. 就是去读这个json文件的一个工具函数
def get_backend_doc_information():
    """得到后端接口文档信息"""
    r = requests.get('http://127.0.0.1:8000/openapi.json')
    return r.json()

# 2. 保存html文件的工具函数
def save_html(html_path,html_content):
    """保存html的工具"""
    with open(html_path, "w+", encoding="utf-8") as f:
        f.write(html_content)

agent = create_react_agent(
    model=get_silicon(),
    prompt='''
    1. 先根据传入的接口文档url获取接口文档信息。
    2. 根据接口文档创建基于vue做合适的前端html文件并保存。
    ''',
    tools=[get_backend_doc_information,save_html],
)

message = {
    "messages": [
        {
            "role": "user",
            "content": f'''
            前端文件目录地址：D:/workspace/pythonworkspace/chuanzhi/rag_project_empty/frontend
            说明：
            1. 这是一个聊天展示框
            2. 注意聊天要流式输出
            '''
        }
    ]
}
r = agent.invoke(message)
print(r['messages'][-1].content)