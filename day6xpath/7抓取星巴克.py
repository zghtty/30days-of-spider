from lxml import etree

tree = etree.HTML(open('./素材/饮料 _ 星巴克/index.html', 'r', encoding='UTF-8').read())
# print(tree)
li_list = tree.xpath('//div[@class="wrapper fluid margin page-menu-list"]/ul/li')
for li in li_list:
    print(li.xpath('./a/strong/text()')[0])