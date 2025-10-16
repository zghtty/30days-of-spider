import scrapy


class DzSpider(scrapy.Spider):
    name = 'dz'
    # allowed_domains = ['duanzixing.com']
    start_urls = ['http://duanzixing.com/']
    """
    def parse(self, response, **kwargs):
        # print(response)
        # print(response.text)
        # print(response.xpath('//a'))
        # print(response.xpath('//a').extract())
        # print(response.xpath('//a')[0].extract())
        # print(response.xpath('//a').extract_first())
        print(response.xpath('//abc').extract_first())  # None
    """

    def parse(self, response, **kwargs):
        # print(response)
        article_list = response.xpath('//article[@class="excerpt"]')
        data = {}
        for article in article_list:
            # print(article)
            # title = article.xpath('./header/h2/a/text()').extract_first()
            title = article.xpath('./header/h2/a/text()').extract()[0]
            con = article.xpath('./p[@class="note"]/text()').extract_first()
            # print(con)
            data['title'] = title
            data['con'] = con
            # print(data)
            yield data
