import scrapy
from scrapy.linkextractors import LinkExtractor
from scrapy.spiders import CrawlSpider, Rule


class DzSpider(CrawlSpider):
    name = 'dz'
    allowed_domains = ['duanzixing.com']
    start_urls = ['http://duanzixing.com/']

    rules = (
        Rule(LinkExtractor(allow=r'https://duanzixing.com/page/\d+/'), callback='parse_item', follow=False),
    )

    def parse_item(self, response):
        item = {}
        print(response)
        #item['domain_id'] = response.xpath('//input[@id="sid"]/@value').get()
        return item
