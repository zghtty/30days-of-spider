from multiprocessing import Process


def run(i):
    print('开启子进程', i)



if __name__ == '__main__':
    for i in range(10):
        p = Process(target=run, args=(i,))
        p.start()
    # p.join()
    # print('over')
