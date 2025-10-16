import scrapy


class XsSpider(scrapy.Spider):
    name = 'xs'
    # allowed_domains = ['www.xxxx.com']
    start_urls = ['https://user.17k.com/ck/user/myInfo/96139098?appKey=2406394919']

    def start_requests(self):
        # 登陆的url地址
        login_url = 'https://passport.17k.com/ck/user/login'
        data = {
            'loginName': '17346570232',
            'password': 'xlg17346570232',
        }
        # 用于post发起请求
        yield scrapy.FormRequest(login_url, formdata=data, callback=self.do_start_urls)

    # 处理 初始url的
    def do_start_urls(self, response, **kwargs):
        for url in self.start_urls:
            # 携带cookie进行请求
            yield scrapy.Request(url)


    def parse(self, response, **kwargs):
        print(response.text)
