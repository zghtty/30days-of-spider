import requests
from lxml import etree

headers = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36'
}
url = 'https://duanzixing.com/'
res = requests.get(url, headers=headers)
tree = etree.HTML(res.content.decode())
article_list = tree.xpath('//div[@class="content"]/article[@class="excerpt"]')
# print(article_list)
for article in article_list:
    title = article.xpath('./header/h2/a/text()')
    con = article.xpath('./p[@class="note"]/text()')
    print(title)
    print(con)