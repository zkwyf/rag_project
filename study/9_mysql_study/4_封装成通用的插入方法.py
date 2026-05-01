import pymysql
from env.serect import MYSQL_PASSWORD

class MysqlConn:

    def __init__(self):
        self.conn = pymysql.connect(
            host="sh-cdb-au3ihb5u.sql.tencentcdb.com",  # 数据库所在服务器的ip地址
            port=24996,  # mysql数据库的端口号
            user="root",  # 数据库用户名
            password=MYSQL_PASSWORD,  # 数据库密码
            database="aaa",  # 数据库名称
        )

    def insert(self,table_name, datas):
        """
        :param table_name:  表名
        :param datas: 数据 列表[字典], [{id:1,'name':'asd','age':13},{xxx},{xxx}...]
        :return:
        """
        # 传入数据中字典里key名与表的字段名要对应，逻辑上理解传入多少字段就插入多少字段

        # 通过表名与字段名动态生成sql语句
        d = datas[0]
        keys = list(d.keys())
        cols_sql_str = ','.join(keys) # 拼出字段名
        values_sql_str = ','.join(['%s'] * len(keys))
        sql = f"insert into {table_name} ({cols_sql_str}) values ({values_sql_str})"
        # 调整数据格式
        # 把 [{key1:valve1,key2:valve2}] -> [(value1,valve2)]
        ds = [tuple(d.values()) for d in datas]
        with self.conn.cursor() as cursor:
            cursor.executemany(sql,ds) # 批量插入
        self.conn.commit()



if __name__ == '__main__':
    mc = MysqlConn()
    #a = mc.insert('person',[{'id':10,'name':'asd','age':13},{'id':11,'name':'aaa','age':44}])
    mc.insert('aaa',[{'id':10,'v':'asd','sss':'sad'},{'id':11,'v':'aaa','sss':'asdad'}])





