import threading

name = 'lucky'
def run():
    global name
    print(name)
    name = '迪丽热巴'
    print(name)



if __name__ == '__main__':
    t = threading.Thread(target=run)
    t.start()
    t.join()
    print(name)
    print('over')