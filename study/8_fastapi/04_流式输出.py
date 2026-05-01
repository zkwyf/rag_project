from fastapi import FastAPI
from fastapi.responses import StreamingResponse # 导入流式响应
import time

app = FastAPI()

# 假设一个每秒生出一行文本的生成器函数
def generate_text():
    for i in range(5):
        time.sleep(1)
        yield f"这是行 {i}\n"

@app.get("/chat")
def stream_text():
    # 确保返回的是流式生成器
    return StreamingResponse(generate_text(),media_type="text/plain")

if __name__ == "__main__":
    import uvicorn
    # /docs打开前端
    uvicorn.run(app, host="127.0.0.1", port=8000)