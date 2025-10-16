import threading


def run():
    print('run===============')



# 3秒以后执行run方法
threading.Timer(3, run).start()