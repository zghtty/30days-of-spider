import scrapy
from scrapy.linkextractors import LinkExtractor
from scrapy.spiders import CrawlSpider, Rule


class DsSpider(CrawlSpider):
    name = 'ds'
    # allowed_domains = ['www.dushu.com']
    start_urls = ['http://www.dushu.com/book/1188_1.html']
    # https://www.dushu.com/book/1188_1.html
    rules = (
        # 匹配页码
        Rule(LinkExtractor(allow=r'/book/1188_\d+\.html'), callback='parse_item', follow=False),
    )

    def parse_item(self, response):
        # item = {}
        # return item
        detail_url = response.xpath('//div[@class="book-info"]/h3/a/@href').extract()
        # print(detail_url)
        for url in detail_url:
            new_url = response.urljoin(url)
            # print(new_url)
            yield scrapy.Request(new_url, callback=self.parse_detail, meta={'url': response.request.url})


    def parse_detail(self, response):
        title = response.xpath('/html/body/div[6]/div[1]/div[1]/h1/text()').extract_first()
        print(response.meta['url'], response.request.url, title)