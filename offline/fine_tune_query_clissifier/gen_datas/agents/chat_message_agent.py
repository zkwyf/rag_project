from conn.llms import get_deepseek
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import PromptTemplate

def gen():
    prompt = PromptTemplate(template="""
    给我生成500个闲聊问题，例如
    - 今天天气好吗？
    - 你叫什么名字？
    以json格式返回，字段
    chats: list(列表中每个元素是string)
    """)
    chain = prompt|get_deepseek()|JsonOutputParser()
    return chain.invoke({})['chats']

def process():
    questions =  gen()
    return [{'query': question, 'label':'闲聊'} for question in questions]

if __name__ == '__main__':
    print(process())
