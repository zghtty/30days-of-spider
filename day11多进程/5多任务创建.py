from multiprocessing import Process
import time


def run():
    print('lucky is a good man')
    time.sleep(1)


if __name__ == '__main__':
    t1 = time.time()
    j = []
    # 创建多任务并发执行  干活
    for i in range(5):
        # 创建子进程
        p1 = Process(target=run)
        p1.start()  # 开启子进程
        j.append(p1)

    # 集体等待所有子进程干活
    for x in j:
        x.join()   # 主进程等待子进程
    print('over', time.time() - t1)