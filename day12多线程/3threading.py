import os
import threading


def run():
    os.system('notepad')



if __name__ == '__main__':
    # 创建线程对象
    t = threading.Thread(target=run)
    t.start()  # 开启线程
    t.join()  # 阻塞等待子线程
    print('over')