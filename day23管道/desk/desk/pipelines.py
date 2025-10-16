# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
import scrapy
from itemadapter import ItemAdapter
from scrapy.pipelines.images import ImagesPipeline   #导入图片管道


# 图片下载管道
class ImgPipeline(ImagesPipeline):
    def get_media_requests(self, item, info):
        # 获取图片url
        url = item['src']
        yield scrapy.Request(url=url)


    def file_path(self, request, response=None, info=None, *, item=None):
        # 获取图片url
        # url = item['src']
        'https://desk-fd.zol-img.com.cn/t_s1280x1024c5/g5/M00/0D/03/ChMkJl3bhMuIQca3AAJqR9mGNE8AAvaJwBbwXYAAmpf807.jpg'
        file_name = item['src'].split('/')[-1]  # 获取文件名
        # return file_name   # 图片存储到img路径下
        return '/a/b/c/' + file_name  # 图片存储到./img/a/b/c路径下



    def item_completed(self, results, item, info):
        return item





















class DeskPipeline:
    def process_item(self, item, spider):
        return item
