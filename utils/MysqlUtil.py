import pymysql

DEV_MYSQL_HOST = "127.0.0.1"
DEV_MYSQL_USER = "fortune"
DEV_MYSQL_PWD = "jyq260031297"

PRD_MYSQL_HOST = "139.196.225.217"
PRD_MYSQL_USER = "fortune_user"
PRD_MYSQL_PWD = "!Q2w3e4r5t^Y"

"""
Mysql 帮助类
"""
class MySQLUtil:
    def __init__(self, db:str=""):
        self.host = PRD_MYSQL_HOST
        self.user = PRD_MYSQL_USER
        self.password = PRD_MYSQL_PWD
        self.database = "pipeline"
        self.charset = "utf8mb4"
        self.conn = None  # 数据库连接

        
    def __enter__(self):
        """进入 with 块时调用：建立连接并返回"""
        self.conn = pymysql.connect(
            host=self.host,
            user=self.user,
            password=self.password,
            database=self.database,
            charset=self.charset,
        )
        self.cursor = self.conn.cursor()
        return self

    def query(self, sql, params=None):
        with self.conn.cursor() as cursor:
            cursor.execute(sql, params or ())
            return cursor.fetchall()

    def execute(self, sql, params=None):
        with self.conn.cursor() as cursor:
            cursor.execute(sql, params or ())
            self.conn.commit()
            return cursor.rowcount
    
    def executeretid(self, sql, params=None):
        with self.conn.cursor() as cursor:
            cursor.execute(sql, params or ())
            self.conn.commit()
            return cursor.lastrowid

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.conn:
            if exc_type:  # 若代码块发生异常，回滚事务
                self.conn.rollback()
            else:  # 无异常，提交事务
                self.conn.commit()
            self.conn.close()  # 关闭连接
            self.conn = None
        # 处理异常：返回 False 表示不抑制异常（让异常继续抛出）
        return False
