import scrapy
from selenium.webdriver import Chrome, ChromeOptions
from selenium.webdriver.chrome.options import Options

class WySpider(scrapy.Spider):
    name = 'wy'
    # allowed_domains = ['news.163.com/domestic']
    start_urls = ['http://news.163.com/domestic/']

    # 处理selenium
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument('--disable-gpu')
    # 防止检测
    option = ChromeOptions()
    option.add_experimental_option('excludeSwitches', ['enable-automation'])
    driver = Chrome(options=option, chrome_options=chrome_options)

    href_index = [1, 2]  # 索引为1 和2的 才是国内国际的url
    page_url = []   # 存储我们需要抓取国内和国际的url地址 用于selenium进行请求
    def parse(self, response, **kwargs):
        # 抓取国内国际的url
        href_list = response.xpath('/html/body/div/div[3]/div[2]/div[2]/div/ul/li/a/@href').extract()
        for i in range(len(href_list)):
            # 如果当前索引存在于href_index 则进行抓取  因为当前为国内和国际的url
            if i in self.href_index:
                url = href_list[i]  # 获取url
                self.page_url.append(url)
                yield scrapy.Request(url, callback=self.parse_detail)

    # 处理请求国内和国际的请求
    def parse_detail(self, response, **kwargs):
        print(response.text)
        detail_url = response.xpath('/html/body/div/div[3]/div[3]/div[1]/div[1]/div/ul/li/div/div/a/@href').extract()
        for url in detail_url:
            yield scrapy.Request(url, callback=self.parse_detail_con)


    def parse_detail_con(self, response, **kwargs):
        title = response.xpath('//*[@id="container"]/div[1]/h1/text()').extract_first()
        con = response.xpath('//*[@id="content"]/div[2]//text()').extract_first()
        data = {'title': title, 'con': con}
        print(data)
        yield data

