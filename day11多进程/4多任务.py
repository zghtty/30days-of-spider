from multiprocessing import Process
import time


def run():
    print('lucky is a good man')
    time.sleep(1)


if __name__ == '__main__':
    # 创建子进程
    p1 = Process(target=run)
    p2 = Process(target=run)
    p1.start()  # 开启子进程
    p2.start()  # 开启子进程
    p1.join()   # 主进程等待子进程
    p2.join()   # 主进程等待子进程
    print('over')