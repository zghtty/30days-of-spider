import requests
import json
# http://www.iciba.com/fy
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36'
}
# 异步加载的url
url = 'http://ifanyi.iciba.com/index.php?c=trans&m=fy&client=6&auth_user=key_web_fanyi&sign=9cfdff94c4346abc'
# 携带的表单数据
data = {
    'from': 'en',
    'to': 'zh',
    'q': 'lucky',
}
# 发起post请求 并携带表单数据
res = requests.post(url=url, data=data, headers=headers)
# print(res.json())
out_dict = json.loads(res.content.decode('UTF-8'))
# print(out_dict)
print(out_dict['content']['out'])