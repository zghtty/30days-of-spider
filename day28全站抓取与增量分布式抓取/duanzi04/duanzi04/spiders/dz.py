import scrapy
from scrapy_redis.spiders import RedisSpider   # 导入分布式的spider
# class DzSpider(scrapy.Spider):
class DzSpider(RedisSpider):
    name = 'dz'
    # allowed_domains = ['duanzixing.com']
    # start_urls = ['http://duanzixing.com/']
    # lpush duanzi https://duanzixing.com/page/1/
    redis_key = 'duanzi'
    def parse(self, response, **kwargs):
        # print(response)
        for i in range(1, 11):
            url = 'https://duanzixing.com/page/%d/'%i
            yield scrapy.Request(url=url, callback=self.parse_detail)

    def parse_detail(self, response, **kwargs):
        article_list = response.xpath('//article[@class="excerpt"]')
        for article in article_list:
            data = {}
            url = article.xpath('./header/h2/a/@href').extract_first()
            title = article.xpath('./header/h2/a/text()').extract_first()
            con = article.xpath('./p[@class="note"]/text()').extract_first()
            data['title'] = title
            data['con'] = con
            print(data)
            yield data
