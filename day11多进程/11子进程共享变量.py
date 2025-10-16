from multiprocessing import Process

L = ['lucky']

def run():
    print(L)
    L.append('张三')
    print(L)


if __name__ == '__main__':
    p = Process(target=run)
    p.start()
    p.join()
    print(L)
    print('over')