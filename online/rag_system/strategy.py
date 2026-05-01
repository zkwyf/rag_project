from online.rag_system.prompts import PromptManager
from langchain_core.output_parsers import JsonOutputParser
from conn.llms import get_deepseek
'''
在这个脚本里面做一个检索优化策略管理器

1. 负责判断用哪种策略

2. 进行具体query改变
'''

class StrategyManager:

    def __init__(self):
        llm = get_deepseek()
        parser = JsonOutputParser()
        # 初始化四个chain
        # 1. 四分类chain
        self.four_class_chain = PromptManager.get_four_class_prompt()|llm|parser
        # 2. 回溯问题chain
        self.back_chain = PromptManager.get_backtracking_prompt()|llm|parser
        # 3. 假设问题chain
        self.hyde_chain = PromptManager.get_HyDE_prompt()|llm|parser
        # 4. 子查询chain
        self.child_query_chain = PromptManager.get_child_query_prompt()|llm|parser

    # 写四个方法
    # 1. 四分类方法
    def four_class(self, query) -> str:
        result = self.four_class_chain.invoke({"query":query})
        return result['category'] # 返回 A B C D

    # 2. 回溯问题
    def back(self, query) -> str:
        result = self.back_chain.invoke({"query":query})
        return result['simple_query']

    # 3. 假设问题
    def hyde(self, query)-> str:
        result = self.hyde_chain.invoke({"query":query})
        return result['answer']

    # 4. 子查询
    def child_query(self, query) -> list:
        result = self.child_query_chain.invoke({"query":query})
        return result['list']


