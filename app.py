from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware # 导入CORS中间件
from pydantic import BaseModel
from fastapi.responses import StreamingResponse

from online import major


app = FastAPI()
chatbot = major.Chat() # 创建一个rag聊天机器人实例

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 允许所有域名 # 若生产环境则指定域名 例如 ["https://www.example.com"],这指的是前端服务器所在域名，也可以是ip地址
    allow_credentials=True, # 允许携带cookie
    allow_methods=["*"],  # 允许所有方法 方法指的是 get post等
    allow_headers=["*"],  # 允许所有头 头是指请求头 例如 Content-Type, Authorization 等
)

class Query(BaseModel):
    query: str
    session_id: str

@app.get("/hello")
def hello():

    return {"Hello": "World"}


# 最主体的返回接口
@app.post("/chat")
def chat(query: Query):
    """这是rag系统聊天的核心方法，而且它是流式返回的"""
    return StreamingResponse(chatbot.chat(query.query,query.session_id), media_type="text/plain")


@app.get("/new_session",description="创建一个新的会话窗口,就是返回一个uuid")
def new_session():
    return {"session_id": chatbot.new_session()}


@app.post("/delete_session")
def delete_session(session_id:str):
    """删除会话窗口"""
    chatbot.delete_session(session_id)
    return {"message": "删除成功"}


@app.get("/switch_session")
def switch_session(session_id:str):
    """切换会话窗口，返回的是question,answer是，是从旧到新排序的"""
    return chatbot.switch_session(session_id)


@app.get("/session_list")
def session_list():
    """会话窗口列表,是从旧到新排序"""
    return chatbot.session_list()


if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)