import threading

# 创建锁
lock = threading.Lock()

# 上锁
lock.acquire()
# 解锁
lock.release()

print('over')