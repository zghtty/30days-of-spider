'''
当前为抓取ip
'''
import requests
from lxml import etree
from proxy_ip import ProxyIP


def get_ip():
    redis = ProxyIP()
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36'
    }
    """
    url = 'http://www.66ip.cn/index.html'
    req = requests.get(url, headers=headers)
    html = req.content.decode('GBK')
    with open('66.html', 'w', encoding='UTF-8') as f:
        f.write(html)
    """
    with open('66.html', 'r', encoding='UTF-8') as f:
        html = f.read()
    tree = etree.HTML(html)
    # print(html)
    # 获取到当前的ip和端口
    List = tree.xpath('//table/tr/td[1]/text() | //table/tr/td[2]/text()')[4:]
    for i in range(0, len(List), 2):
        # 拼接ip和端口
        ip = List[i] + ':' + List[i+1]
        # print(ip)
        # 扔进redis中
        redis.zset_zadd(ip)
        print(ip, '扔进了redis中')

if __name__ == '__main__':
    get_ip()