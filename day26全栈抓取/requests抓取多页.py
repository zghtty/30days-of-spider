import random
import time
import requests
from lxml import etree


url = 'https://duanzixing.com/page/1/'
headers = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36'
}
res = requests.get(url, headers=headers)
html = res.content.decode('UTF-8')
# print(html)
# 获取多页的页码值
tree = etree.HTML(html)
total_num = int(tree.xpath('/html/body/section/div/div/div[2]/ul/li[6]/a/text()')[0])
# print(href)
new_url = 'https://duanzixing.com/page/%d/'
for i in range(1, total_num + 1):
    url = new_url % i
    res = requests.get(url, headers=headers)
    time.sleep(random.randint(1,5))
    html = res.content.decode('UTF-8')
    tree = etree.HTML(html)
    article_list = tree.xpath('//article[@class="excerpt"]')
    for article in article_list:
        title = article.xpath('./header/h2/a/text()')
        print(url, title)
