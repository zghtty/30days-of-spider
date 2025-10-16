import scrapy
from duanzi01.items import Duanzi01Item  # 导入预定义字段类

class DzSpider(scrapy.Spider):
    name = 'dz'
    # allowed_domains = ['duanzixing.com']
    start_urls = ['http://duanzixing.com/']

    def parse(self, response, **kwargs):
        # print(response)
        total_num = int(response.xpath('/html/body/section/div/div/div[2]/ul/li[6]/a/text()').extract_first())
        # print(total_num)
        for i in range(1, total_num + 1):
            url = 'https://duanzixing.com/page/%d/'%i
            yield scrapy.Request(url=url, callback=self.parse_page, meta={'name': 'lucky'})

    # 对于抓取到多页的内容进行解析处理
    def parse_page(self, response, **kwargs):
        name = response.meta['name']  # 获取上一个方法meta传递过来的参数
        print(name)
        article_list = response.xpath('//article[@class="excerpt"]')
        for article in article_list:
            item = Duanzi01Item()  # 实例化
            title = article.xpath('./header/h2/a/text()').extract_first()
            # print(response.request.url, title)
            item['title'] = title
            # item['url'] = response.request.url
            # print(item)
            yield item