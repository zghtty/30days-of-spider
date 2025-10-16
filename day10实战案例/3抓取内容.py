import requests
from lxml import etree

url = 'https://www.shicimingju.com/book/sanguoyanyi/1.html'
headers = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36'
}

res = requests.get(url, headers=headers)
html = res.content.decode()
tree = etree.HTML(html)
con = tree.xpath('//div[@class="card bookmark-list"]//text()')
print(con)