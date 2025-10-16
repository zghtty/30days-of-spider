'''
通过分析得知  视频由若干个ts文件组成的
ts文件的得来由俩个index.m3u8文件存在的
第一个m3u8文件请求返回的内容 包含第二个m3u8文件的url地址
第二m3u8文件包含所有的ts的片段的地址
搜索第一个m3u8的url 发现在源代码中
那也就是说
通过请求页面源代码 就可以拿到第一个m3u8的地址
请求第一个m3u8的地址就能获取到第二个m3u8的url地址
请求了第二个m3u8的地址  就可以下载所有的ts  线程/协程 进行并发的下载
下载ts片段完成后 进行 视频的拼接
视频的下载 到此结束
'''
import re
import requests
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

url = 'https://www.9tata.cc/play/96310-4-0.html'
headers = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36'
}
session = requests.Session()
res = session.get(url, headers=headers, verify=False)
# 匹配第一个m3u8的url地址
html = res.content.decode()
# 写入到文件中
with open('电视剧源码.html', 'w', encoding='UTF-8') as f:
    f.write(html)

with open('电视剧源码.html', 'r', encoding='UTF-8') as f:
    html = f.read()
# var now="https://ikcdn01.ikzybf.com/20230105/sidUNS3Y/index.m3u8"
# 抓取到了第一次m3u8文件的url
first_m3u8_url = re.search('var now="(.*?index.m3u8)"', html).group(1)
# print(first_m3u8_url)

# 开始请求第一次m3u8文件
first_m3u8_res = session.get(first_m3u8_url, headers=headers, verify=False)
# 第一个m3u8文件内容写入到文件中
with open('index1.m3u8', 'w', encoding='UTF-8') as f:
    f.write(first_m3u8_res.content.decode())

with open('index1.m3u8', 'r', encoding='UTF-8') as f:
    index1_m3u8 = f.read()

'''
https://ikcdn01.ikzybf.com/20230105/sidUNS3Y/index.m3u8
https://ikcdn01.ikzybf.com/20230105/sidUNS3Y/2000kb/hls/index.m3u8
2000kb/hls/index.m3u8

'''
first_m3u8_url = 'https://ikcdn01.ikzybf.com/20230105/sidUNS3Y/index.m3u8'
# print()
# 获取第二个m3u8文件的url
second_m3u8_url = first_m3u8_url.rsplit('/', 1)[0] + '/' + repr(index1_m3u8).split('\\n')[-1].replace("'", '')
# 开始请求第一次m3u8文件
first_m3u8_res = session.get(second_m3u8_url, headers=headers, verify=False)
# 第一个m3u8文件内容写入到文件中
with open('second_m3u8.m3u8', 'w', encoding='UTF-8') as f:
    f.write(first_m3u8_res.content.decode())

with open('second_m3u8.m3u8', 'r', encoding='UTF-8') as f:
    second_m3u8 = f.read()
print(second_m3u8)



