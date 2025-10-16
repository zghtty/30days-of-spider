import os.path
import requests



def download_one_m3u8(url, path):
    '''
    下载单个ts文件的函数
    :param url: 下载ts文件的url
    :param path: 存储ts路径
    :return:
    '''
    # 进行循环下载 如果有的url下载缓慢 超出了下载时间 则跑出异常重新下载
    while True:
        try:
            res = requests.get(url, headers=headers, timeout=120)
            # 下载ts文件  文件名为 0.ts 1.ts 2ts ...
            with open(path, 'wb') as f:
                f.write(res.content)
            print(path, '下载完成===')
            break
        except Exception as e:
            print(path, '下载失败 重新下载', e)



def download_all_m3u8(second_m3u8_url, path):
    with open('index.m3u8', 'r', encoding='UTF-8') as f:
        data = f.readlines()

    if not os.path.exists(path):
        os.mkdir(path)

    i = 0
    for line in data:
        # 跳过# 号开头的注释
        if line.startswith('#'):
            continue
        # 拼接真真ts的url地址
        ts_url = second_m3u8_url.rsplit('/', 1)[0] + '/' + line.strip()
        new_path = os.path.join(path, str(i) + '.ts')
        download_one_m3u8(ts_url, new_path)
        i += 1

if __name__ == '__main__':
    headers = {
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36'
    }
    second_m3u8_url = 'https://ikcdn01.ikzybf.com/20230105/sidUNS3Y/2000kb/hls/index.m3u8'
    path = 'ts'  # 存储所有下载后的ts文件
    download_all_m3u8(second_m3u8_url, path)
