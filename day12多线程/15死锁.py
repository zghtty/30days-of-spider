import threading

lock = threading.Lock()

# lock.acquire()
# print('锁1')
# lock.release()
# lock.acquire()
# print('锁2')
# lock.release()

lock.acquire()
lock.acquire()
print('锁1')
lock.release()

print('over')