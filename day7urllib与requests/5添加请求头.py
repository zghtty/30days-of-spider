import requests
# 请求头添加
headers = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36'
}
url = 'http://www.baidu.com'
# 请求头通过headers关键字参数进行添加
response = requests.get(url, headers=headers)
print(response.content.decode())