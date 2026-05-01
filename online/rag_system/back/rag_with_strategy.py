# 导包
from managers import vectorstore
from conn.llms import get_deepseek
from langchain_core.output_parsers import StrOutputParser
from online.rag_system.prompts import PromptManager as pm
from online.rag_system.strategy import StrategyManager
'''
需求：把检索优化策略用上
'''

class RagSystem:

    def __init__(self):
        self.vs = vectorstore.VectorStore()
        self.chain = pm.get_rag_prompt()|get_deepseek()|StrOutputParser()
        # 初始化 策略管理器
        self.sm = StrategyManager()


    # 子查询
    def _subquery(self,query_orginal,query_list):
        # query_orginal 原始问题
        docs = set()
        # 1. 首先传入的是query的列表。
        for query in query_list:
            # 2. 每个子查询都去向量检索一次
            docs_ = set(self.vs.hybrid_search(query))
            # 3. 结果合并起来,顺便去重
            docs |= docs_
        # 4. 还得重排序
        return self.vs.rerank(query_orginal, docs) # 返回一个排序后的结果docs


    def query(self,query_text):
        # 先判断用哪种优化策略
        flag = self.sm.four_class(query_text)
        # 要对query_text进行改变，然后再去向量检索
        if flag == "D": # 回溯问题
            query_update = self.sm.back(query_text)
        elif flag=='B': # 假设问题
            query_update = self.sm.hyde(query_text)
        elif flag=='C': # 子查询
            query_list = self.sm.child_query(query_text)
            query_update = query_list # 获取子查询列表
        else:
            query_update = query_text # 直接检索，不需要任何额外操作

        if type(query_update)==list: # 子查询
            # 使用子查询的函数
            docs = self._subquery(query_text,query_update)
        else:
            # 使用正常检索的函数
            docs = self.vs.hybrid_search_with_rerank(query_update) # 用更新过query_update去向量检索
        context = "\n".join(docs)

        # 注意：最后负责生成回复的query应该要用最原始的query
        return self.chain.stream({"context":context, "query":query_text})

if __name__ == '__main__':
    rs = RagSystem()
    from utils.general_utils import globle_util as gu
    gu.stream_print(rs.query("langchain是什么？"))