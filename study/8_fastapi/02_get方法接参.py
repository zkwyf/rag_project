from fastapi import FastAPI

app = FastAPI()

# 方法 1
@app.get("/api/hello/{name}") # 直接在路径中提取参数
def hello(name):
    return {"Hello": name}

# 方法 2
@app.get("/api/hello2")
def hello2(name):
    '''
    通过在路径中?key=value的形式传参
    例如http://127.0.0.1:8000/api/hello2?name=qqq
    '''
    return {"Hello": name}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)