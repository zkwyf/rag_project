from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware # 导入CORS中间件

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 允许所有域名 # 若生产环境则指定域名 例如 ["https://www.example.com"],这指的是前端服务器所在域名，也可以是ip地址
    allow_credentials=True, # 允许携带cookie
    allow_methods=["*"],  # 允许所有方法 方法指的是 get post等
    allow_headers=["*"],  # 允许所有头 头是指请求头 例如 Content-Type, Authorization 等
)

@app.get("/")
def hello():
    return {"Hello": "World"}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)