'''
当前项目的入口文件
'''
from multiprocessing import Process
from get_ip import get_ip  # 获取ip
from app import run   #  获取可用ip
from test_ip import run as test_ip  # 获取测试ip


def main():
    # 开启抓取ip
    Process(target=get_ip).start()
    # 开启测试ip
    Process(target=test_ip).start()
    # 开启获取ip
    Process(target=run).start()


if __name__ == '__main__':
    main()

"""
class A:
    def start(self):
        pass

A().start()
"""

# [名称][0] [url][0]
# insert into 表名 values(f"{title}", f"{url}"),(f"{title}", f"{url}"),(f"{title}", f"{url}")


