import scrapy


class DsSpider(scrapy.Spider):
    name = 'ds'
    # allowed_domains = ['www.dushu.com/book/1188_1.html']
    start_urls = ['http://www.dushu.com/book/1188_1.html']

    def parse(self, response, **kwargs):
        # print(response)
        # 抓取书的详情
        detail_url = response.xpath('//div[@class="bookslist"]/ul/li/div/h3/a/@href').extract()
        # print(detail_url)
        for url in detail_url:
            # 拼凑完整url
            new_url = response.urljoin(url)
            # print(new_url)
            yield scrapy.Request(url=new_url, callback=self.parse_detail)

        # 多页的页码
        for i in range(1, 30000):
            page_url = 'https://www.dushu.com/book/1188_%d.html'%i
            yield scrapy.Request(url=page_url, callback=self.parse)



    def parse_detail(self, response, **kwargs):
        title = response.xpath('/html/body/div[6]/div[1]/div[1]/h1/text()').extract_first()
        print(title)
        yield {'title': title}
