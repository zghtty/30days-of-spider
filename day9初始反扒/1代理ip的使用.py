import requests


proxy = {
    'http': 'http://42.177.56.232:4252'
}

url = 'http://httpbin.org/ip'
# 使用代理访问当前的url地址
res = requests.get(url, proxies=proxy)
print(res.text)



