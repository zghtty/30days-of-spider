import random
import threading
import time


def run():
    print('线程', threading.current_thread().name, '开始')
    time.sleep(random.randint(1, 3))
    print('线程', threading.current_thread().name, '结束')


if __name__ == '__main__':
    t = threading.Thread(target=run)
    t.start()
    t.join()
    print('over')