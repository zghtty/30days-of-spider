from multiprocessing import Process, Manager


def run(l):
    print(l)
    for i in range(5):
        print(i, '被添加进去了~')
        l.append(i)


if __name__ == '__main__':
    # 列表共享
    l = Manager().list()
    # print(l)
    p = Process(target=run, args=(l,))
    p.start()
    p.join()
    print('外部打印', l)
    print('over')