import time
from concurrent.futures import ThreadPoolExecutor, as_completed


def run(i):
    print(i, '开始')
    time.sleep(2)
    print(i, '结束')
    return i


pool = ThreadPoolExecutor(3)

# 创建线程池的三种方式

# 任务放入线程池
for i in range(6):
    pool.submit(run, i)
tasks = [pool.submit(run, i) for i in range(6)]
# pool.shutdown()
# print(tasks)
# print(as_completed(tasks))
for f in as_completed(tasks):
    print(f.result())
