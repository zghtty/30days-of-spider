import json
import os
import scrapy
import re

class WxSpider(scrapy.Spider):
    name = 'wx'
    # allowed_domains = ['www.wx.com']
    start_urls = ['https://ks.wangxiao.cn/']

    def parse(self, response, **kwargs):
        # print(response)
        # 抓取一级菜单标题
        first_title = response.xpath('//ul[@class="first-title"]/li')
        # 抓二级菜单
        for li in first_title:
            # 获取一级菜单名称
            one_title_name = li.xpath('./p/span/text()').extract_first()
            # 匹配二级菜单
            send_title = li.xpath('./div[@class="send-title"]/a')
            for a in send_title:
                # 二级菜单的名称
                two_title_name = a.xpath('./text()').extract_first()
                # 二级菜单的url 并替换为考点练习的url
                two_title_url = response.urljoin(a.xpath('./@href').extract_first()).replace('TestPaper', 'exampoint')
                # https://ks.wangxiao.cn/TestPaper/list?sign=jz1
                # https://ks.wangxiao.cn/exampoint/list?sign=jz1
                # print(one_title_name, two_title_name, two_title_url)
                # yield scrapy.Request(url=two_title_url, callback=self.parse_two_title, meta={'one_title_name': one_title_name, 'two_title_name': two_title_name})
        yield scrapy.Request(url='https://ks.wangxiao.cn/exampoint/list?sign=jz1', callback=self.parse_two_title, meta={'one_title_name': '工程类', 'two_title_name': '一级建造师'})

    # 请求二级菜单
    def parse_two_title(self, response, **kwargs):
        one_title_name = response.meta['one_title_name']
        two_title_name = response.meta['two_title_name']
        # 抓取三级菜单
        a_list = response.xpath('//div[@class="filter-item"]/a')
        for a in a_list:
            # 抓取三级菜单的名称
            three_title_name = a.xpath('./text()').extract_first()
            # 抓取三级菜单的url
            three_title_url = response.urljoin(a.xpath('./@href').extract_first())
            # print(one_title_name, two_title_name, three_title_name, three_title_url)
            # yield scrapy.Request(url=three_title_url, callback=self.parse_three_title, meta={'one_title_name': one_title_name, 'two_title_name': two_title_name, 'three_title_name': three_title_name})
        yield scrapy.Request(url='https://ks.wangxiao.cn/exampoint/list?sign=jz1&subsign=22c51d8d3ccb4e309a60', callback=self.parse_three_title, meta={'one_title_name': '工程类', 'two_title_name': '一级建造师', 'three_title_name': '建设工程经济'})

    # 解析处理三级菜单
    def parse_three_title(self, response, **kwargs):
        one_title_name = response.meta['one_title_name']
        two_title_name = response.meta['two_title_name']
        three_title_name = response.meta['three_title_name']
        # 抓取章节
        chapter_item = response.xpath('//ul[@class="chapter-item"]')
        if chapter_item:
            for ul in chapter_item:
                # 抓取章节名称  替换里面的空白字符
                chapter_fl = re.sub('\s', '', ''.join(ul.xpath('./li[1]/text()').extract()))
                # print(chapter_fl)
                section_item = ul.xpath('.//ul[@class="section-item"]')
                if section_item:
                    for section in section_item:
                        section_fl = re.sub('\s', '', ''.join(section.xpath('./li[1]/text()').extract()))
                        # print(section_fl)
                        section_point_item = section.xpath('./ul[@class="section-point-item"]')
                        # 拼凑路径
                        path = os.path.join(one_title_name, two_title_name,three_title_name, chapter_fl, section_fl)
                        if section_point_item:
                            for section_point in section_point_item:
                                section_point_item_fl = re.sub('\s', '', ''.join(section_point.xpath('./li[1]/text()').extract()))
                                yield from self.send_post(section_point, path, section_point_item_fl)

                        else:
                            yield from self.send_post(section, path, section_fl)

    # 处理发送post 题目的方法
    def send_post(self, response, path, section_point_item_fl):
        url = 'https://ks.wangxiao.cn/practice/listQuestions'
        sign = response.xpath('./li[3]/span/@data_sign').extract_first()
        subsign = response.xpath('./li[3]/span/@data_subsign').extract_first()
        top = response.xpath('./li[2]/text()').extract_first().split('/')[1]
        # 发送post数据
        data = {
            'examPointType': "",
            'practiceType': "2",
            'questionType': "",
            'sign': sign,
            'subsign': subsign,
            'top': top,
        }
        # 发送post请求
        yield scrapy.Request(url, body=json.dumps(data), headers={'Content-Type': ' application/json;charset=UTF-8'}, callback=self.parse_subject, method="POST")

    # 后去题目的响应
    def parse_subject(self, response):
        # 取出题目
        data = response.json()['Data']
        # print(data)
        if data:
            for item in data:
                # 获取题目
                questions = item['questions']
                if questions:
                    for question in questions:
                        # 用单独方法进行处理
                        subject = self.parse_questions(question)
                        print(subject)
                        yield {'subject': subject}

    # 专门用于处理题目的
    def parse_questions(self, question):
        content = question['content']  # 题目
        options = question['options']  # 选项
        all = ''
        right_name = ''  # 正确答案
        # 循环选项
        for opt in options:
            name = opt['name'] # 选项 A B C...
            opt_content = opt['content']  # 选项内容
            all = all + name + opt_content + '\n'
            # 查找正确答案
            if opt['isRight'] == 1:
                right_name = name
        textAnalysis = '正确答案为' + right_name + question['textAnalysis']
        subject = '题目为: ' + content + '\n' + all + textAnalysis
        return subject
        '''
        题目为: <p>某施工企业拟从银行借款500万元，期限为5年，年利率8%，下列还款方式中，施工企业支付本利和最
        多的还款方式是（ &nbsp; ）</p>
        A每年年末偿还当期利息，第5年年末一次还清本金
        B第5年年末一次还本付息
        C每年年末等额本金还款，另付当期利息
        D每年年末等额本息还款
        正确答案为B<p>在利率不变的情况下，在下一年需要偿还的费用越多，产生的利息也就越多，本利和也就越多。</
        p><p>用通俗的话来说就是，一直不还钱，最后一次性把本金和利息还完，利滚利，利生利，本利和就最多。如果
        做题的时候，你还是不确定，也没有理解这个概念，可以自己带两个数字进去按照选项都计算一下，最后再比较大
        小，但是比较耗费时间，不建议采用。</p><p>【知识点】利息的计算</p><p>【考点】利息的计算</p><p>【考查
        方向】概念释义</p><p>【难度】易</p><p>【题库维护老师：hejiade】</p>
        '''