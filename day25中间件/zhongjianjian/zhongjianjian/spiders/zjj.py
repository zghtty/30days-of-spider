import scrapy


class ZjjSpider(scrapy.Spider):
    name = 'zjj'
    # age = 18
    allowed_domains = ['www.baidu.com']
    start_urls = ['http://www.baidu.com/']

    def parse(self, response, **kwargs):
        print(response)
