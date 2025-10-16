import time
from concurrent.futures import ThreadPoolExecutor, as_completed

data = []
def run(i):
    print(i, '开始')
    time.sleep(2)
    print(i, '结束')
    # return i
    data.append(i)

pool = ThreadPoolExecutor(3)

# 任务放入线程池
tasks = [pool.submit(run, i) for i in range(6)]
pool.shutdown()
# 获取返回值
print(data)