from multiprocessing import Process, Manager

def run(d):
    print(d)
    d['name'] = 'lucky'
    d['age'] = 18
    d['sex'] = 'man'

if __name__ == '__main__':
    # 创建进程通信字典
    d = Manager().dict()
    # print(d)  # {}
    # exit()
    d['hobby'] = '热爱学习~ 勤劳工作, 踏踏实实, 热爱生活~'
    p = Process(target=run, args=(d, ))
    p.start()
    p.join()
    print('外部打印', d)
    print('over')