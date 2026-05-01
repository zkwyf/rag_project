# 导包
from managers import vectorstore
from conn.llms import get_deepseek
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
# query -> 文档
# 文档拼成 上下文字符串
# query和上下文字符串拼成prompt
# 去调llm生成回复

# 这个脚本要不要改动？
# 因为目前已经加入了混合检索，重排序，以及父子文档等一系列的优化，所以这个负责生成的脚本要不要适应做一些改动？

class RagSystem:

    def __init__(self):
        self.vs = vectorstore.VectorStore()
        # 定义prompt的模板
        prompt = '''
                    你是一个基于知识库问答的助手,
                    请根据提供的上下文回答问题
                    上下文:
                    {context}
                    问题:
                    {query}
                    回复:
                    '''
        prompt = PromptTemplate.from_template(template=prompt)
        self.chain = prompt|get_deepseek()|StrOutputParser()

    def query(self,query_text):
        # 1. 通过query得到文档
        docs = self.vs.hybrid_search(query_text)
        # 2. 把文档成 上下文字符串
        context = "\n".join([doc['text'] for doc in docs])
        # 3. 去调llm生成回复
        return self.chain.stream({"context":context, "query":query_text})

if __name__ == '__main__':
    rs = RagSystem()
    from utils.general_utils import globle_util as gu
    gu.stream_print(rs.query("langchain是什么？"))