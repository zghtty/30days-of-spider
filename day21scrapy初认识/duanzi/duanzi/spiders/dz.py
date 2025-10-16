import scrapy


class DzSpider(scrapy.Spider):
    name = 'dz'
    # 允许抓取域名的网址
    # allowed_domains = ['duanzixing.com']
    # 起始url
    start_urls = ['http://duanzixing.com/']

    def parse(self, response, **kwargs):
        print(response)
        '''
        - response.url：当前响应的url地址
        - response.request.url：当前响应对应的请求的url地址
        - response.headers：响应头
        - response.request.headers：当前响应的请求头
        - response.body：响应体，也就是html代码，byte类型
        - response.text  返回响应的内容 字符串
        - response.status：响应状态码
        '''
        print(response.url, '当前响应的url地址')
        print(response.request.url,'当前响应对应的请求的url地址')
        print(response.headers, '响应头')
        print(response.request.headers, '当前响应的请求头')
        print(response.status, '响应状态码')
        print(response.text, '返回响应的内容 字符串')
        print(response.body, '响应体，也就是html代码，byte类')
