import pymysql

class DB:
    def __init__(self, host='127.0.0.1', user='root', password='123456', database='test'):
        self.db = pymysql.connect(host=host, user=user, password=password, database=database,port=3306)
        # 设置字符集  防止乱码
        self.db.set_charset('utf8')
        # 创建游标对象
        self.cursor = self.db.cursor()
    # 增删改方法
    def other(self, sql):
        try:
            # 执行SQL语句
            self.cursor.execute(sql)
            self.db.commit()
            return True
        except:
            self.db.rollback()
            return False
    # 查
    def select(self, sql, row=1):
        # 执行SQL语句
        self.cursor.execute(sql)
        if row == 1:
            print(self.cursor.fetchone())
        else:
            # 获取所有
            print(self.cursor.fetchall())

    # 和init刚好想法  这个是当前对象使用完毕会自动执行 或者使用del 会被触发 常用于释放资源
    def __del__(self):
        # 关闭数据库连接
        self.db.close()

db = DB()
# 查询
db.select('select * from user', 2)