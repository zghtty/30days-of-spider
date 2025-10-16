from multiprocessing import Process, Manager

def run(q):
    # 放入put  获取get
    q.put('name')
    q.put('age')
    q.put('sex')


if __name__ == '__main__':
    # 创建进程通信字典
    q = Manager().Queue()
    # print(q)  # {}
    # exit()
    p = Process(target=run, args=(q, ))
    p.start()
    p.join()
    print('外部打印', q)
    # 如果队列中没有数据 会阻塞等待
    print(q.get())
    print(q.get())
    print(q.get())
    # print(q.get())
    try:
        print(q.get(timeout=3))  # 阻塞等待时间   3秒
    except:
        pass
    print('over')