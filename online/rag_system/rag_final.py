# 导包
from managers import vectorstore
from conn.llms import get_deepseek
from langchain_core.output_parsers import StrOutputParser
from online.rag_system.prompts import PromptManager as pm
from online.rag_system.strategy import StrategyManager
from online.rag_system.query_classifier import Classifier
from utils.general_utils.loggers import logger
from utils.general_utils.time_util import timer


import time
'''
需求：加入意图识别
'''

class RagSystem:

    @ timer
    def __init__(self):
        self.vs = vectorstore.VectorStore()
        llm = get_deepseek()
        self.chain = pm.get_rag_prompt()|llm|StrOutputParser()
        # 初始化 策略管理器
        self.sm = StrategyManager()
        self.qc = Classifier() # 创建一个query_classifier对象

        # 新建一个负责直接回复chain
        self.chat_chain = pm.get_chat_prompt()|llm|StrOutputParser()

    @ timer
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

    @ timer
    # 先解耦掉得到文档及生成答案的过程
    def _get_docs(self,query_text):
        # 先判断用哪种优化策略
        flag = self.sm.four_class(query_text)
        logger.info(f"query优化策略: {flag}")
        # 要对query_text进行改变，然后再去向量检索
        if flag == "D":  # 回溯问题
            query_update = self.sm.back(query_text)
        elif flag == 'B':  # 假设问题
            query_update = self.sm.hyde(query_text)
        elif flag == 'C':  # 子查询
            query_list = self.sm.child_query(query_text)
            query_update = query_list  # 获取子查询列表
        else:
            query_update = query_text  # 直接检索，不需要任何额外操作

        if type(query_update) == list:  # 子查询
            # 使用子查询的函数
            docs = self._subquery(query_text, query_update)
        else:
            # 使用正常检索的函数
            docs = self.vs.hybrid_search_with_rerank(query_update)  # 用更新过query_update去向量检索
        return docs
    @ timer
    def query_with_strategy(self,query_text,history):
        docs = self._get_docs(query_text)
        context = "\n".join(docs)
        # 注意：最后负责生成回复的query应该要用最原始的query
        return self.chain.stream({"context":context, "query":query_text,"history":history})
    @ timer
    def query(self,query, history):

        if query=='':
            logger.error("query不能为空")
            raise Exception("query不能为空")

        # 此处意图识别判断query要不要进复杂的rag部分
        # 可以调用query_classfier里面的方法
        if self.qc.get_query_type( query) == 1:
            logger.info("进入复杂rag")
            # 进入复杂rag
            return self.query_with_strategy(query,history)
        else:
            logger.info("进入简单rag")
            # LLM直接回复
            return self.chat_chain.stream({"query":query,"history":history})


    # 给测试用的接口
    def query_for_evaluate(self,query):
        # 只需在此得到docs作为上下文
        docs = self._get_docs(query)
        context = "\n".join(docs)
        # 然后在此使用invoke方法返回response
        reponse_str = self.chain.invoke({"context":context, "query":query,"history":''})
        return reponse_str, docs

if __name__ == '__main__':
    rs = RagSystem()
    #a = rs.query_for_evaluate("rag是什么？")
    from utils.general_utils import globle_util as gu
    gu.stream_print(rs.query("你好吗",''))

