import scrapy
from scrapy.linkextractors import LinkExtractor
from scrapy.spiders import CrawlSpider, Rule


class DzSpider(CrawlSpider):
    name = 'dz'
    # allowed_domains = ['duanzixing.com']
    start_urls = ['http://duanzixing.com/']

    rules = (
        # [0-9]{1,}  \d+
        # Rule(LinkExtractor(allow=r'https://duanzixing.com/page/\d+/'), callback='parse_item', follow=False),
        Rule(LinkExtractor(allow=r'https://duanzixing.com/page/\d+/'), callback='parse_item', follow=True),
        # Rule(LinkExtractor(allow=r'Items/'), follow=True),
    )

    def parse_item(self, response):
        item = {}
        print(response, response.request.url)
        return item
