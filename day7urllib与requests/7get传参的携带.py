import requests
'''
get传参的格式
网址?key=value   携带一对值
网址?key1=value1&key2=value2...   携带多个
'''
# 请求头添加
headers = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36',
    'Cookie': 'BIDUPSID=AB42CDA596BF7DF03DEB567416CCF8A0; PSTM=1661948308; BAIDUID=EA4E48A8C8ADFD84F7A20F57EA6E997C:FG=1; BAIDUID_BFESS=EA4E48A8C8ADFD84F7A20F57EA6E997C:FG=1; ZFY=bXq:A1UqXLEjfvyyPn3UNhyzjnmDaTrBwLxNzI01QBqE:C; COOKIE_SESSION=1054678_1_5_8_6_5_1_0_5_5_0_0_1054714_0_39_0_1673266048_1667483923_1673266009%7C9%232711562_3_1667483916%7C2; BD_UPN=12314753; BA_HECTOR=a52ga004a40ga4802k8lalio1htff5s1k; BDORZ=B490B5EBF6F3CD402E515D22BCDA1598; BD_HOME=1; H_PS_PSSID=36556_38092_38054_37910_37989_37927_37873_26350_37958_38096_38008_37881; BD_CK_SAM=1; PSINO=2; delPer=0; BDRCVFR[dG2JNJb_ajR]=mk3SLVN4HKm; BDRCVFR[-pGxjrCMryR]=mk3SLVN4HKm; BDRCVFR[tox4WRQ4-Km]=mk3SLVN4HKm; BDRCVFR[A24tJn4Wkd_]=mk3SLVN4HKm; userFrom=www.baidu.com; ab_sr=1.0.1_ZGFjMjE5ZTFkZTJiNmZhOGE1MzUzYjZmNDQzOWYwZTE0NmVjZjVkNGI2NWQ3NmIwNGUwZWNiMDk5OTQyMWQ4OWNkOWZkMGEzYTRkNjhhZmMwMTEwY2RlODQ2MzljOGExZDY5ZTVhYjM0YjU1NWEzMGNlYzY4ZTk3NTM4MDQ2OTAwN2MyZTUwYzZhYzBhMWRhNzQ4NTY0MjM2NjQxOGQxZg==; H_PS_645EC=9520wjaftJxENWf14HIReDjl4w%2FIKV5nEyUPnjhiIrrqs%2BzbikU2S3jp%2FM0; B64_BOT=1; channel=baidu-image; baikeVisitId=d8baea8b-ee9c-413c-84e9-7ed16b3cc174'
}
url = 'https://www.baidu.com/s'
# 携带的get传参
params = {
    'wd': '迪丽热巴'
}
# 携带了请求头个get参数
response = requests.get(url, headers=headers, params=params)
# print(response.content.decode())
print(response.url)