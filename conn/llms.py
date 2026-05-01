from langchain_ollama import OllamaEmbeddings
from langchain_openai import ChatOpenAI

def get_embeddings_model():
    return OllamaEmbeddings(
        model="nomic-embed-text:latest"
    )

def get_deepseek():
    from env import deepseek_envs
    return ChatOpenAI(
        model="deepseek-chat",
        base_url="https://api.deepseek.com",

    )

def get_silicon():
    from env import silicon_envs
    llm = ChatOpenAI(
            model="Qwen/Qwen3-Coder-480B-A35B-Instruct",
            base_url='https://api.siliconflow.cn/v1',
        )
    return llm

if __name__ == "__main__":
    #embeddings = get_embeddings_model()
    #print(len(embeddings.embed_query("这是测试数据")))
    llm = get_silicon()
    a = llm.invoke("你好")
    print(a)