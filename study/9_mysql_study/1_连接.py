import pymysql
from env.serect import MYSQL_PASSWORD

myconn = pymysql.connect(
    host="sh-cdb-au3ihb5u.sql.tencentcdb.com", # 数据库所在服务器的ip地址
    port=24996, # mysql数据库的端口号
    user="root", # 数据库用户名
    password=MYSQL_PASSWORD, # 数据库密码
    database="aaa", # 数据库名称
)

print(myconn)




