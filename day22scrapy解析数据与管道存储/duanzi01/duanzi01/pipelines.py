# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter


class Duanzi01Pipeline:
    # scrapy 开启时执行一次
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
