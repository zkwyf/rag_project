
from conn.llms import get_deepseek
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import PromptTemplate
from offline.fine_tune_query_clissifier.gen_datas.my_tools import read_chunks

def gen(context):
    prompt = PromptTemplate(template="""
    根据这个给定的文档给我生成一些针对这个文档用户可能提出的问题：
    {context}
    以json格式返回，字段
    knowledges: list
    """)
    chain = prompt|get_deepseek()|JsonOutputParser()
    return chain.invoke({'context': context})['knowledges']

def process():
    knowledges = []
    for context in read_chunks.get_all_chunks():
        for question in gen(context):
            knowledges.append({'query': question, 'label': '特定知识'})
    return knowledges

if __name__ == '__main__':
    print(process())