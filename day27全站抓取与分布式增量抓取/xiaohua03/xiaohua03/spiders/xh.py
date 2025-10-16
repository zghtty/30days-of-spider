import scrapy


class XhSpider(scrapy.Spider):
    name = 'xh'
    allowed_domains = ['xiaohua.com']
    start_urls = ['http://xiaohua.com/']

    def parse(self, response, **kwargs):
        totla_num = int(response.xpath('//*[@id="Pager"]/a[12]/@href').extract_first().split('=')[-1])
        # print(totla_num)
        for i in range(1, totla_num + 1):
            url = 'https://www.xiaohua.com/hot?page=%d'%i
            # 对于多页的url再次进行请求
            yield scrapy.Request(url, callback=self.parse_detail)

    def parse_detail(self, response, **kwargs):
        item = {}
        print(response)
        # title = response.xpath('//div[@class="one-cont-font clearfix"]/a/i/text()').get()
        title = response.xpath('//div[@class="one-cont-font clearfix"]/a/i/text()').extract()
        con = response.xpath('//p[@class="fonts"]/a/text()').extract()
        item['title'] = title
        item['con'] = con
        print(item)
        yield item