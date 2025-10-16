# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter

import pymysql
from pymongo import MongoClient

# 写入到MySQL中
class Duanzi01Pipeline:
    def open_spider(self, spider):
        # 创建MySQL数据库的连接
        self.db = pymysql.connect(host='127.0.0.1', port=3306, user='root', password='123456', db='duanzi', charset='UTF8')
        # 创建游标对象
        self.cursor = self.db.cursor()

    def process_item(self, item, spider):
        try:
            # 容易出现问题的地方就在SQL
            sql = f'insert into dz values("{item["title"]}", "{item["con"]}")'
            self.cursor.execute(sql)
            self.db.commit()
        except Exception as e:
            print('插入数据库出现错误  错误原因是:', e)
            print(sql)
            self.db.rollback()
        return item

    def close_spider(self, spider):
        self.db.close()


# 写入到mongo中
class Duanzi02Pipeline:
    def open_spider(self, spider):
        # mongodb的连接
        self.con = MongoClient(host='127.0.0.1', port=27017)
        # 选择集合
        self.collection = self.con.duanzi.dz

    def process_item(self, item, spider):
        # 插入数据
        self.collection.insert_one(item)
        return item

    def close_spider(self, spider):
        # 关闭连接
        self.con.close()


# 写入到文件中
class Duanzi03Pipeline:
    def open_spider(self, spider):
        print('open_spider')
        self.f = open('duanzi.text', 'w', encoding='UTF-8')

    # 每次yield过来的数据都执行
    def process_item(self, item, spider):
        # print(item)
        # 写入到文件中
        self.f.write(item['title'] + item['con'] + '\n')
        return item

    # scrapy关闭时执行一次
    def close_spider(self, spider):
        self.f.close()
        print('close_spider')
