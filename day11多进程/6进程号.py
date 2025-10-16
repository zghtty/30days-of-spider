# 进程号 可以在任务管理器中查看
import time
from multiprocessing import Process
import os


def run():
    print('子进程开启', '当前子进程编号', os.getpid(), '父进程编号', os.getppid())
    time.sleep(10000)



if __name__ == '__main__':
    p = Process(target=run)
    p.start()
    p.join()
    print('over')