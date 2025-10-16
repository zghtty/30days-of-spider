import re
import requests
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


def get_m3u8(url):
    session = requests.Session()
    res = session.get(url, headers=headers, verify=False)
    # 匹配第一个m3u8的url地址
    html = res.content.decode()

    # var now="https://ikcdn01.ikzybf.com/20230105/sidUNS3Y/index.m3u8"
    # 抓取到了第一次m3u8文件的url
    first_m3u8_url = re.search('var now="(.*?index.m3u8)"', html).group(1)

    # 开始请求第一次m3u8文件
    first_m3u8_res = session.get(first_m3u8_url, headers=headers, verify=False)
    # 获取第二个m3u8文件的url
    second_m3u8_url = first_m3u8_url.rsplit('/', 1)[0] + '/' + repr(first_m3u8_res.content.decode()).split('\\n')[-1].replace("'", '')
    # 开始请求第一次m3u8文件
    second_m3u8_res = session.get(second_m3u8_url, headers=headers, verify=False)
    # 最终的m3u8文件的内容
    with open('index.m3u8', 'w', encoding='UTF-8') as f:
        f.write(second_m3u8_res.content.decode())
    return second_m3u8_url




if __name__ == '__main__':
    url = 'https://www.9tata.cc/play/96310-4-0.html'
    headers = {
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36'
    }
    get_m3u8(url)