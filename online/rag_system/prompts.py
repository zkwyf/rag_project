# 管理提示词

from langchain_core.prompts import PromptTemplate



class PromptManager:

    def __init__(self):
        pass

    @staticmethod
    def get_rag_prompt():
        # rag检索增强生成的prompt也写在这里
        prompt = '''
                你是一个基于知识库问答的助手,
                请根据提供的上下文回答问题，历史聊天记录当作背景记忆
                上下文:
                {context}
                历史聊天记录：
                {history}
                问题:
                {query}
                回复:
                '''
        prompt = PromptTemplate.from_template(template=prompt)
        return prompt


    @staticmethod
    def get_backtracking_prompt():
        # 回溯问题prompt
        prompt = '''
                请把问题简化成一种更基础，更通用的表达方式,只需回复简化后的问题即可，不用给解释。
                以json返回，字段
                - simple_query: 简化后的问题
                
                问题:{query}
                '''
        prompt = PromptTemplate.from_template(template=prompt)
        return prompt

    @staticmethod
    def get_HyDE_prompt():
        # 假设问题prompt
        prompt = '''
            请给问题生成一个假设的答案，只需回答生成的假设答案即可，不用给解释。
            以json返回，字段
            - answer: 假设的答案
            
            问题:{query}
        '''
        prompt = PromptTemplate.from_template(template=prompt)
        return prompt

    @staticmethod
    def get_child_query_prompt():
        # 子查询分解prompt
        prompt = '''
            请把问题分解成更小的子问题, 以json返回，字段如下：
            - list: 示例[子问题1,子问题2,....]
            
            问题:{query}
        '''
        prompt = PromptTemplate.from_template(template=prompt)
        return prompt

    @staticmethod
    # 四分类问题的prompt
    def get_four_class_prompt():
        # 四分类问题prompt，给llm解释一下什么是那些具体的优化策略
        prompt = """
                你是一个智能助手，负责分析用户查询 {query}，并从以下四种检索增强策略中选择一个最适合的策略，返回策略类别，不需要解释过程。
                类别枚举： A：直接检索。 B：假设问题检索(HyDe) C:子查询检索 D:回溯问题检索

                以下是几种检索增强策略及其适用场景：

                1.  **直接检索：** 
                    * 描述：对用户查询直接进行检索，不进行任何增强处理。
                    * 适用场景：适用于查询意图明确，需要从知识库中检索**特定信息**的问题，例如：
                        * 示例：
                            * 查询：AI 学科学费是多少？
                            * 查询：JAVA的课程大纲是什么？

                2.  **假设问题检索（HyDE）：**
                    * 描述：使用 LLM 生成一个假设的答案，然后基于假设答案进行检索。
                    * 适用场景：适用于查询较为抽象，直接检索效果不佳的问题，例如：
                        * 示例：
                            * 查询：人工智能在教育领域的应用有哪些？

                3.  **子查询检索：**
                    * 描述：将复杂的用户查询拆分为多个简单的子查询，分别检索并合并结果。
                    * 适用场景：适用于查询涉及多个实体或方面，需要分别检索不同信息的问题，例如：
                        * 示例：
                            * 查询：比较 Milvus 和 Zilliz Cloud 的优缺点。

                4.  **回溯问题检索：**
                    * 描述：将复杂的用户查询转化为更基础、更易于检索的问题，然后进行检索。
                    * 适用场景：适用于查询较为复杂，需要简化后才能有效检索的问题，例如：
                        * 示例：
                            * 查询：我有一个包含 100 亿条记录的数据集，想把它存储到 Milvus 中进行查询。可以吗？

                直接返回最适合的策略类别，例如 "A"。以json返回，字段：
                - category：A or B or C or D
                """

        prompt = PromptTemplate.from_template(template=prompt)
        return prompt

    @staticmethod
    def get_chat_prompt():
        prompt = '''
                    你是一个专门回答AI问题的助手，可以引导用户问一些AI相关的问题。
                    历史聊天记录：{history} 
                    
                    用户的询问：{query}
                '''
        prompt = PromptTemplate.from_template(template=prompt)
        return prompt




if __name__ == '__main__':
    from langchain_core.output_parsers import JsonOutputParser
    from conn import llms
    llm = llms.get_deepseek()
    pm = PromptManager()
    #back_prompt = pm.get_backtracking_prompt()
    #hyde_prompt = pm.get_HyDE_prompt()
    #child_query_prompt = pm.get_child_query_prompt()

    #back_chain = back_prompt|llm.bind(max_tokens=128)|JsonOutputParser()
    #hyde_chain = hyde_prompt|llm.bind(max_tokens=64)|JsonOutputParser()
    #child_query_chain = child_query_prompt|llm|JsonOutputParser()
    #print("back_chain: ")
    #print(back_chain.invoke({"query":"我有一个包含 100 亿条记录的数据集，想把它存储到 Milvus 中进行查询。可以吗？"}))
    #print("hyde_chain: ")
    #print(hyde_chain.invoke({"query":"如何学习Python编程？"}))
    #print("child_query_chain: ")
    #print(child_query_chain.invoke({"query":"langchain是什么？"}))
    four_class_prompt = pm.get_four_class_prompt()
    four_class_chain = four_class_prompt|llm.bind(max_tokens=8)|JsonOutputParser()
    print(four_class_chain.invoke({"query":"我有一个包含 500 亿条记录的数据集，想把它存储到 Milvus 中进行查询。可以吗？"}))