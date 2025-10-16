import os
import threading


def run():
    os.system('notepad')



if __name__ == '__main__':
    # 创建多个子线程
    t1 = threading.Thread(target=run)
    t2 = threading.Thread(target=run)
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    print('over')