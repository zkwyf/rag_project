from online.rag_system import rag_final
from managers.mysql_manager import HistoryManager
from utils.general_utils.globle_util import stream_print
from online.mysql_search.bm25_search import BM25Search
# 后端程序入口
# 做一个全局的聊天程序

class Chat:
    def __init__(self):
        self.rs = rag_final.RagSystem() # 创建一个rag系统实例
        self.hm = HistoryManager() # 创建一个history管理器实例
        self.bm25 = BM25Search() # 创建一个bm25搜索实例


    def new_session(self):
        return self.hm.new_session()

    def session_list(self):
        return self.hm.session_list()

    def switch_session(self,session_id):
        return self.hm.switch_session(session_id)

    def delete_session(self,session_id):
        self.hm.delete_session(session_id)

    def chat(self, query,session_id):
        # 先经过FQA匹配，匹配出答案则直接返回即可，否则再进入rag系统进行查询
        response = self.bm25.search(query)
        if not response:
            # 获取history
            historys = self.hm.get_history(session_id)
            response = self.rs.query(query,historys) # 调用rag系统进行查询

        answer = ''
        for r in response:
            yield r
            answer += r
        self.hm.insert_history(session_id, query, answer) # 插入历史记录


if __name__ == '__main__':
    c = Chat()
    session_id = "333"
    while 1:
        query = input("请输入问题：")
        if query == "exit":
            break

        resonse = c.chat(query,session_id)
        stream_print(resonse)

