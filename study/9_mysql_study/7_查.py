
import pymysql
from env.serect import MYSQL_PASSWORD
from pymysql.cursors import DictCursor # 导入字典游标

class MysqlConn:

    def __init__(self):
        self.conn = pymysql.connect(
            host="sh-cdb-au3ihb5u.sql.tencentcdb.com",  # 数据库所在服务器的ip地址
            port=24996,  # mysql数据库的端口号
            user="root",  # 数据库用户名
            password=MYSQL_PASSWORD,  # 数据库密码
            database="aaa",  # 数据库名称
            cursorclass=DictCursor # 设置字典游标，让查询返回字典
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

    # 执行方法，可以用做删除或者纯跑sql语句
    def excute(self,sql):
        """
        :param sql: 示例 sql: "DELETE FROM table WHERE question='问题1'"
        :return: None
        """
        with self.conn.cursor() as cursor:
            cursor.execute(sql)
        self.conn.commit()

    # 查询方法
    def search(self,sql):
        """
        :param sql: 示例 sql: "SELECT * FROM table WHERE question='问题1'"
        :return: 列表[字典]
        """
        with self.conn.cursor() as cursor:
            cursor.execute(sql) # 执行sql
            return cursor.fetchall() # 获取结果

# 按规范来说是不执行删除动作的
# 1. 数据本身很有价值，不应删除，如果数据库满了，增加磁盘即可
# 2. 在业务视角里删除数据，是把数据标记为删除，而不是真正的删除
# 3. 为了系统稳定性，删除数据有点危险，所以不提倡


if __name__ == '__main__':
    mc = MysqlConn()
    sql = 'select * from person'
    d = mc.search(sql)
    print(d)


