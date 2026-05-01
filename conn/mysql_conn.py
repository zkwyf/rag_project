import pymysql
from pymysql.cursors import DictCursor # 导入字典游标
from base import config_gen as cfg
from utils.general_utils.loggers import logger
class MysqlConn:

    def __init__(self):
        self.conn = pymysql.connect(
            host=cfg.MYSQL.HOST,  # 数据库所在服务器的ip地址
            port=int(cfg.MYSQL.PORT),  # mysql数据库的端口号
            user=cfg.MYSQL.USER,  # 数据库用户名
            password=cfg.MYSQL.PASSWORD,  # 数据库密码
            database=cfg.MYSQL.DATABASE,  # 数据库名称
            cursorclass=DictCursor # 设置字典游标，让查询返回字典
        )
        logger.info(f"连接Mysql成功")

    def insert(self,table_name, datas):
        self.conn.ping(reconnect=True) # 检测连接是否断开，断开就进行重连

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
        self.conn.ping(reconnect=True)  # 检测连接是否断开，断开就进行重连
        with self.conn.cursor() as cursor:
            cursor.execute(sql)
        self.conn.commit()

    # 查询方法
    def search(self,sql):
        self.conn.ping(reconnect=True)  # 检测连接是否断开，断开就进行重连
        """
        :param sql: 示例 sql: "SELECT * FROM table WHERE question='问题1'"
        :return: 列表[字典]
        """
        with self.conn.cursor() as cursor:
            cursor.execute(sql) # 执行sql
            return cursor.fetchall() # 获取结果



if __name__ == '__main__':
    mc = MysqlConn()
    print(mc.conn.ping())

    zzzz
    sql = 'select * from person'
    d = mc.search(sql)
    print(d)