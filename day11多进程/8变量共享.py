name = 'lucky'


def run():
    global name
    print(name)  # lucky
    name = '张三'
    print(name)  # 张三


if __name__ == '__main__':
    print(name)  # lucky
    run()
    print(name)  # 张三
