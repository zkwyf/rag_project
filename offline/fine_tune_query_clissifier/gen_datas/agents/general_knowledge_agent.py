
from conn.llms import get_deepseek
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import PromptTemplate

def gen():
    prompt = PromptTemplate(template="""
    给我生成500个AI方面的通用知识问题，例如
    - LLM是什么？
    - 什么是NLP？
    以json格式返回，字段
    knowledges: list(列表中每个元素是string)
    """)
    chain = prompt|get_deepseek()|JsonOutputParser()
    return chain.invoke({})['knowledges']

def process():
    questions =  gen()
    return [{'query': question, 'label':'通用知识'} for question in questions]


if __name__ == '__main__':
    print(process())