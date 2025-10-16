import time
from multiprocessing import Pool, cpu_count

def run(i):
    print(i)
    time.sleep(5)


if __name__ == '__main__':
    # 默认的并发数为核心数
    print('你的电脑核心数为', cpu_count())
    # 创建进程池
    # pool = Pool()   # 默认核心数并发数量
    pool = Pool(3)   # 3个并发
    # 创建10个进程
    for i in range(1, 11):
        # 任务放进进程成
        pool.apply_async(run, args=(i,))

    pool.close()  # 关闭进程池
    pool.join()   # 池子阻塞等待
    print('over')