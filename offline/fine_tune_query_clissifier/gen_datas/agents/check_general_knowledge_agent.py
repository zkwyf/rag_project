from conn.llms import get_deepseek
from langgraph.prebuilt import create_react_agent
from managers.vectorstore import VectorStore
from langchain_core.tools import tool
from utils.general_utils import prase_json

VS = VectorStore()

@tool
def knowledge_search(query):
    """
    使用知识库进行查询
    """
    return VS.hybrid_search_with_rerank(query)

def process(query):
    prompt = """
        判断用户问题是如下哪种分类：
        0.闲聊
        1.通用知识
        2.特定知识
        注意：区分通用知识和特定知识的重点是将其去知识库内查一查，如果知识库的内容很符合用户的问题，则它是特定知识问题。知识库存的都是LLM相关的内容，
        以及langchain,ollama等工具使用方式。
        以json返回，字段：
        - flag: 0 or 1 or 2
        重要！只需返回json，其余废话不要说
    """
    agent = create_react_agent(get_deepseek(), # 传一个llm
                               tools=[knowledge_search], # 工具列表
                               prompt=prompt
                               )

    response  = agent.invoke({'messages': [{'role': 'human', 'content': query}]})
    results = prase_json.parse( response['messages'][-1].content)
    return  results['flag'] if results else 1
