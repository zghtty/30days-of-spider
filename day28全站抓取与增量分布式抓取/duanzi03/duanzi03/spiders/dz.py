import scrapy
from redis import Redis

class DzSpider(scrapy.Spider):
    name = 'dz'
    allowed_domains = ['duanzixing.com']
    start_urls = ['http://duanzixing.com/']
    # redis实例化
    r = Redis(password='123456')

    def parse(self, response, **kwargs):
        # print(response)
        for i in range(1, 11):
            url = 'https://duanzixing.com/page/%d/'%i
            yield scrapy.Request(url=url, callback=self.parse_detail)

    def parse_detail(self, response, **kwargs):
        article_list = response.xpath('//article[@class="excerpt"]')
        for article in article_list:
            url = article.xpath('./header/h2/a/@href').extract_first()
            if self.r.sadd('urls', url) == 1:
                print('有新数据 正在抓取中....')
                data = {}
                title = article.xpath('./header/h2/a/text()').extract_first()
                con = article.xpath('./p[@class="note"]/text()').extract_first()
                data['title'] = title
                data['con'] = con
                yield data
            else:
                print('没有新数据')
