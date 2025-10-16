import random
import threading
import time


def run(i):
    print('线程', threading.current_thread().name, '开始', i)
    time.sleep(random.randint(1, 3))
    print('线程', threading.current_thread().name, '结束', i)


if __name__ == '__main__':
    j = []  # 存储当前的线程对象
    for i in range(1, 6):
        t = threading.Thread(target=run, args=(i,))
        t.start()
        j.append(t)
    print(j)
    # 统一阻塞等待
    for x in j:
        x.join()
    print('over')