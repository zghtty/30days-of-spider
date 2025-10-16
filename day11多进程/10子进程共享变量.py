from multiprocessing import Process


name = 'lucky'
def run():
    global name
    print(name)  # lucky
    name = '张三'
    print(name)  # 张三



if __name__ == '__main__':
    p = Process(target=run)
    p.start()
    p.join()
    print(name)
    print('over')