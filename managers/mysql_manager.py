from conn import mysql_conn
from utils.general_utils.globle_util import get_uuid
from datetime import datetime
from base import configs as cfg


class QuestionManager:

    def __init__(self):
        self.mysql_conn = mysql_conn.MysqlConn()
        self.table_name = "jpkb"

    def insert_questions(self,questions):
        '''
        :param table_name:  表名
        :param questions: 数据 列表[字典], [{'subjectame':'asd','question':xxxx,'answer':xxxx},{xxx},{xxx}...]
        '''
        for q in questions:
            q["id"] = get_uuid()
        self.mysql_conn.insert(self.table_name,questions)

    def get_all_questions(self):
        '''
        :return: 数据列表[str,str]
        '''
        sql = f'select question from {self.table_name}'
        rs = self.mysql_conn.search(sql=sql)
        return [q['question'] for q in rs]

    def get_anwear_by_question(self,question):
        '''
        :param question: 问题
        :return: 答案
        '''
        sql = f'select answer from {self.table_name} where question="{question}"'
        rs = self.mysql_conn.search(sql=sql)
        if rs:
            return rs[0]['answer']
        else:
            return None

class HistoryManager:

    def __init__(self):
        self.mysql_conn = mysql_conn.MysqlConn()
        self.table_name = "conversation"
        self.history_number = cfg.HISTORY_NUMBER
        self.show_history = cfg.SHOW_HISTORY_NUMBER

    # 插入历史记录
    def insert_history(self,session_id,question,answer):
        '''
        :param table_name:  表名
        :param datas: 数据 列表[字典], [{id:1,'name':'asd','age':13},{xxx},{xxx}...]
        '''
        d = {"id":get_uuid(),
             "session_id":session_id,
             "question":question,
             "answer":answer,
             "create_time":datetime.now(), # python的datatime与mysql的datatime可以无缝转换
             "status":1 # 1表示正常，0表示删除
             }
        self.mysql_conn.insert(self.table_name,[d])

    # 获取历史记录
    def get_history(self,session_id):
        # 1. 要查没被删除，就是status=1的
        # 2. 要查最近一定数量的聊天，不是全部，要指定limit，并且以时间排序
        sql = f"select question,answer from {self.table_name} where session_id={session_id} and status=1 " \
              f"order by create_time desc limit {self.history_number}"
        historys = self.mysql_conn.search(sql=sql)

        # 顺序需要考虑一下,倒叙一下，因为LLM会认为输入的顺序是时间是从旧到新，而目前的history是新到旧的，所以reversed倒叙一下
        historys = reversed(historys)
        history_str = '\n\n'.join([f"question: {h['question']}\nanswer: {h['answer']}" for h in historys])
        # 返回的是一个拼接好的history字符串
        return history_str

    # 返回一个新的会话id
    def new_session(self):
        return get_uuid()

    # 删除会话窗口
    def delete_session(self,session_id):
        sql = f"update {self.table_name} set status=0 where session_id={session_id}"
        self.mysql_conn.excute(sql=sql)

    # 切换会话窗口
    def switch_session(self,session_id):
        sql = f"select question,answer from {self.table_name} where session_id={session_id} and status=1 " \
              f"order by create_time desc limit {self.show_history}"
        historys = self.mysql_conn.search(sql=sql)
        historys = reversed(historys)
        return list(historys)
    # 会话窗口列表
    def session_list(self):
        # 得到所有去重后的session,把它最早的一个question里的前6个token作为这个session的名字返回
        sql = f'select substring(question,1,6) as name, session_id from {self.table_name} where status=1 order by create_time asc'
        sessions = self.mysql_conn.search(sql=sql)
        names = []
        processed_session = []
        for s in sessions:
            if s['session_id'] not in processed_session:
                processed_session.append(s['session_id'])
                names.append({'session_name':s['name'],'session_id':s['session_id']})
        return names

if __name__ == "__main__":
    # hm = HistoryManager()
    # session_id = "1111"
    # question = '你好吗999'
    # answer = '我很好999'
    # #hm.insert_history(session_id,question,answer)
    # #historys = hm.get_history(session_id)
    # #print(historys)
    # print(hm.switch_session(session_id))

    qm = QuestionManager()
    print(qm.get_anwear_by_question('没有队列boot_queue'))

