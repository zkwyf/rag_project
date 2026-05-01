from fastapi import FastAPI

app = FastAPI()
@app.get("/")
def hello():
    return {"Hello": "World"}

# 在用户视角里，只读的权限用get,有写入权限的用post.
# 如果搞不清楚都用post

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)



