from conn import redis_conn

R = redis_conn.RedisConn()
ttl = 86400 # 24小时

class QuestionCache:

    @staticmethod
    def insert_questions(questions):
        '''
        :param questions: [str1,str2,]每个字符串就是question
        :return:
        '''
        R.client.rpush("questions", *questions)
        R.expire("questions", ttl)

    @staticmethod
    def get_question_by_index(id):
        '''
        :param id: int对应列表中question的下标
        :return: str question
        '''
        return R.client.lindex("questions", id)

    @staticmethod
    def get_all_questions():
        '''
        :return: 得到所有的question
        '''
        return R.client.lrange("questions", 0, -1)



class AnswerCache:

    @staticmethod
    def set_answer(query, answer):
        R.client.set(f"answer:{query}", answer,ex=ttl)

    @staticmethod
    def get_answer(query):
        return R.client.get(f"answer:{query}")


if __name__ == "__main__":
    a = QuestionCache.get_question_by_index(1)
    print(a)
