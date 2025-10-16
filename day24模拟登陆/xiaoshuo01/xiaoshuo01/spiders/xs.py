import scrapy


class XsSpider(scrapy.Spider):
    name = 'xs'
    # allowed_domains = ['user.17k.com']
    start_urls = ['https://user.17k.com/ck/user/myInfo/96139098?appKey=2406394919']

    def parse(self, response, **kwargs):
        print(response.text)
