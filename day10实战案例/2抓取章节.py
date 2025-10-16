import requests
from lxml import etree

url = 'https://www.shicimingju.com/book/sanguoyanyi.html'
headers = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36'
}
res = requests.get(url, headers=headers)
html = res.content.decode()
# print(html)
tree = etree.HTML(html)
li_list = tree.xpath('//div[@class="book-mulu"]/ul/li')
for li in li_list:
    mulu = li.xpath('./a/text()')
    href = li.xpath('./a/@href')
    print(mulu, href)
