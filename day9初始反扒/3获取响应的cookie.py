import requests

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36'
}
# 获取从服务器端响应的cookie
url = 'https://xueqiu.com/'
res = requests.get(url, headers=headers)
# print(res.cookies)  # 获取服务器端返回的cookie
# print(dict(res.cookies))  # 获取服务器端返回的cookie  并转换为字典
cookies = dict(res.cookies)
url = 'https://xueqiu.com/statuses/hot/listV2.json?since_id=-1&max_id=448676&size=15'
# 此刻携带cookie参数进行请求 cookie值为字典类型
res = requests.get(url, headers=headers, cookies=cookies)
# print(res.json())
print(res.content.decode())