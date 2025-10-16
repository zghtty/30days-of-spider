import os.path

import requests


headers = {
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36'
    }

with open('index.m3u8', 'r', encoding='UTF-8') as f:
    data = f.readlines()

path = 'ts'  # 存储所有下载后的ts文件
if not os.path.exists(path):
    os.mkdir(path)
'''
拼接 真正ts片段的url
# 第二次m3u8文件的ur
https://ikcdn01.ikzybf.com/20230105/sidUNS3Y/2000kb/hls/index.m3u8
# ts的url
https://ikcdn01.ikzybf.com/20230105/sidUNS3Y/2000kb/hls/82cQEPJ8.ts
'''
second_m3u8_url = 'https://ikcdn01.ikzybf.com/20230105/sidUNS3Y/2000kb/hls/index.m3u8'
i = 0
for line in data:
    # 跳过# 号开头的注释
    if line.startswith('#'):
        continue
    # 拼接真真ts的url地址
    ts_url = second_m3u8_url.rsplit('/', 1)[0] + '/' + line.strip()
    res = requests.get(ts_url, headers=headers)
    # 下载ts文件  文件名为 0.ts 1.ts 2ts ...
    with open(os.path.join(path, str(i)+'.ts'), 'wb') as f:
        f.write(res.content)
    i += 1


