import requests


headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36'
}
url = "https://xueqiu.com/"
session = requests.Session()  # 实例化session  自动维护cookie
session.get(url, headers=headers)  # 这里的请求的目的 就是为了拿到响应的cookie


url = "https://xueqiu.com/statuses/hot/listV2.json?since_id=-1&max_id=448676&size=15"
res = session.get(url, headers=headers)
print(res.text)