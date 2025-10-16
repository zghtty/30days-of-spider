import scrapy
from scrapy.linkextractors import LinkExtractor
from scrapy.spiders import CrawlSpider, Rule


class XhSpider(CrawlSpider):
    name = 'xh'
    allowed_domains = ['xiaohua.com']
    start_urls = ['http://xiaohua.com/']

    rules = (
        # 提取所有
        # Rule(LinkExtractor(allow=r''), callback='parse_item', follow=False),
        # 提取页码
        # /hot?page=4
        Rule(LinkExtractor(allow=r'/hot\?page=\d+'), callback='parse_item', follow=False),
        # Rule(LinkExtractor(allow=r'/hot\?page=\d+'), callback='parse_item', follow=True),
        # xpath
        # Rule(LinkExtractor(restrict_xpaths=r'//*[@id="Pager"]/a'), callback='parse_item', follow=False),
        # css
        # Rule(LinkExtractor(restrict_css=r'#Pager > a'), callback='parse_item', follow=False),

    )

    def parse_item(self, response):
        item = {}
        print(response)
        # title = response.xpath('//div[@class="one-cont-font clearfix"]/a/i/text()').get()
        title = response.xpath('//div[@class="one-cont-font clearfix"]/a/i/text()').extract_first()
        con = response.xpath('//p[@class="fonts"]/a/text()').extract_first()
        item['title'] = title
        item['con'] = con
        print(item)
        return item
