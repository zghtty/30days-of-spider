import scrapy
from scrapy.linkextractors import LinkExtractor
from scrapy.spiders import CrawlSpider, Rule


class Ds2Spider(CrawlSpider):
    name = 'ds2'
    # allowed_domains = ['www.dushu.com/book/1188_1.html']
    start_urls = ['http://www.dushu.com/book/1188_1.html']

    rules = (
        # 获取多页的url
        Rule(LinkExtractor(allow=r'/book/1188_\d+\.html'), follow=False),
        # 获取每页的详情的url
        Rule(LinkExtractor(allow=r'/book/\d+/'), callback='parse_item', follow=False),
    )

    def parse_item(self, response):
        # 获取到了详情里面的内容了
        title = response.xpath('/html/body/div[6]/div[1]/div[1]/h1/text()').extract_first()
        print(response.request.url, title)