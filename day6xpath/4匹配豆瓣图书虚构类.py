from lxml import etree
# 实例化
tree = etree.HTML(open('./素材/豆瓣.html', 'r', encoding='UTF-8').read())
'''
抓取封面
标题
简介
'''
li_list = tree.xpath('//ul[@class="cover-col-4 clearfix"]/li')
for li in li_list:
    img = li.xpath('./a/img/@src')
    title = li.xpath('./div/h2/a/text()')
    # info1 = li.xpath('./div/p[@class="color-gray"]/text()')
    # info2 = li.xpath('./div/p[@class="detail"]/text()')
    info = li.xpath('./div/p[@class="color-gray"]/text() | ./div/p[@class="detail"]/text()')
    print(info)