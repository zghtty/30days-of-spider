import re
import requests
import urllib3
import os.path
import os
from concurrent.futures import ThreadPoolExecutor, wait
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
    # 创建线程池
    pool = ThreadPoolExecutor(60)
    tasks = []
    i = 0
    for line in data:
        # 跳过# 号开头的注释
        if line.startswith('#'):
            continue
        # 拼接真真ts的url地址
        ts_url = second_m3u8_url.rsplit('/', 1)[0] + '/' + line.strip()
        new_path = os.path.join(path, str(i) + '.ts')
        # download_one_m3u8(ts_url, new_path)
        # 添加到线程池中
        tasks.append(pool.submit(download_one_m3u8, ts_url, new_path))
        i += 1
    # 集体等待
    wait(tasks)


def do_m3u8():
    '''
    将我们的m3u8文件中的ts文件 和下载后的名称进行一一对应
    :return:
    '''
    with open('index.m3u8', 'r', encoding='UTF-8') as f:
        data = f.readlines()
    f = open(os.path.join(path, 'index.m3u8'), 'w', encoding='UTF-8')
    i = 0
    for line in data:
        # 跳过# 号开头的注释
        if line.startswith('#'):
            f.write(line)
        else:
            f.write(str(i)+'.ts'+'\n')
            i += 1


def merge(filename='out'):
    '''
    视频合并
    :return:
    '''
    # 进入到下载后ts 的目录
    os.chdir(path)
    #视频合并的命令
    os.system(f'ffmpeg -i index.m3u8 -c copy {filename}.mp4')
    print(f'视频{filename} 合并成功====')

if __name__ == '__main__':
    url = 'https://www.9tata.cc/play/96310-4-0.html'
    headers = {
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36'
    }
    # 下载最终m3u8文件 并返回第二次请求m3u8的url
    second_m3u8_url = get_m3u8(url)
    # second_m3u8_url = 'https://ikcdn01.ikzybf.com/20230105/sidUNS3Y/2000kb/hls/index.m3u8'
    path = 'ts'  # 存储所有下载后的ts文件
    # 进行下载
    download_all_m3u8(second_m3u8_url, path)
    # 处理m3u8文件 和视频下载的名称进行一一对应
    do_m3u8()
    # 视频合并
    merge()