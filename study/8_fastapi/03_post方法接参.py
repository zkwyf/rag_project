from fastapi import FastAPI
from pydantic import BaseModel # 导入pydantic的basemodel

class Query(BaseModel):
    query: str
    session_id: str

app = FastAPI()


@app.post("/chat")
def query(query: Query):
    pass
    return {"query":query.query,"session_id":query.session_id}

if __name__ == "__main__":
    import uvicorn
    # /docs打开前端
    uvicorn.run(app, host="127.0.0.1", port=8001)