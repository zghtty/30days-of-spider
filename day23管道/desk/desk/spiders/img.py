import scrapy


class ImgSpider(scrapy.Spider):
    name = 'img'
    # allowed_domains = ['desk.zol.com.cn/dongman/']
    start_urls = ['http://desk.zol.com.cn/dongman/']

    def parse(self, response, **kwargs):
        # print(response)
        # 获取到详情也得url列表
        detail_href_list = response.xpath('//ul[@class="pic-list2  clearfix"]/li/a/@href').extract()
        for url in detail_href_list:
            # 获取到完整的url
            full_url = response.urljoin(url)
            # 过滤掉url中带有exe的url地址
            if full_url.find('exe') != -1:
                continue
            # 对详情页进行发起请求
            yield scrapy.Request(url=full_url, callback=self.parse_detail)

    # 对于详情页面的处理
    def parse_detail(self, response, **kwargs):
        # 获取大图的详情页的url地址
        big_img_detail = response.xpath('//dd[@id="tagfbl"]/a/@href').extract()
        # print(big_img_detail)
        # 过滤广告  只有大于1的时候 当前的url才不是广告
        if len(big_img_detail) > 1:
            # 拼凑完整的大图url
            full_bigimg_url = response.urljoin(big_img_detail[0])
            # 对详情页进行发起请求
            yield scrapy.Request(url=full_bigimg_url, callback=self.parse_bigimg_detail)


    def parse_bigimg_detail(self, response, **kwargs):
        # 获取大图页面里的大图的src地址  因为有多个img标签,  但是其中的大图是第一个img
        src = response.xpath('//img[1]/@src').extract_first()
        print(src)
        yield {'src': src}
