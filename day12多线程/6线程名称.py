import random
import threading
import time


def run():
    print('线程', threading.current_thread().name, '开始')
    time.sleep(random.randint(1, 3))
    print('线程', threading.current_thread().name, '结束')


if __name__ == '__main__':
    j = []  # 存储当前的线程对象
    for i in range(5):
        t = threading.Thread(target=run)
        t.start()
        j.append(t)
    print(j)
    # 统一阻塞等待
    for x in j:
        x.join()
    print('over')