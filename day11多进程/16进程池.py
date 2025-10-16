import time
from multiprocessing import Pool



def run(i):
    print(i)
    time.sleep(2)


if __name__ == '__main__':
    # pool = Pool()
    pool = Pool(3)
    args = [1, 2, 3, 4]
    pool.map(run, args)  # 使用map方法 将任务扔进进程池