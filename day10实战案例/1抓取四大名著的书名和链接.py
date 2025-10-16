import requests
from lxml import etree
url = 'https://www.shicimingju.com/bookmark/sidamingzhu.html'
headers = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36'
}
res = requests.get(url, headers=headers)
html = res.content.decode()
# print(html)
tree = etree.HTML(html)
# 获取包含四大名著标题和url的超链接
a_list = tree.xpath('//div[@class="book-item"]/h3/a')
# print(a_list)

for a in a_list:
    print(a.xpath('./@href')[0])
    print(a.xpath('./text()')[0])