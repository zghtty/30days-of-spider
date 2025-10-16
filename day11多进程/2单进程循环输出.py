import time


def run():
    print('lucky is a good man')
    time.sleep(1)



if __name__ == '__main__':
    t1 = time.time()
    for i in range(5):
        run()
    print(time.time() - t1)