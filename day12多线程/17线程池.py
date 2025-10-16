import time
from concurrent.futures import ThreadPoolExecutor

def run(i):
    print(i, '开始')
    time.sleep(2)
    print(i, '结束')


pool = ThreadPoolExecutor(3)

# 创建线程池的三种方式

# 任务放入线程池
# for i in range(6):
#     pool.submit(run, i)
# pool.shutdown()  #阻塞等待

# 使用列表推导式
# tasks = [pool.submit(run, i) for i in range(6)]
# pool.shutdown()



# 使用map方式
# pool.map(run, range(6))
# pool.shutdown()

