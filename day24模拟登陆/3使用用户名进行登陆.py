import requests


url = 'https://passport.17k.com/ck/user/login'
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36'
}
data = {
    'loginName':'17346570232',
    'password': 'xlg17346570232',
}
res = requests.post(url, headers=headers, data=data)
print(res.text)