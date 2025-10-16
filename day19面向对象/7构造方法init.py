class Test:
    name = 'lucky'
    age = 18

    # 构造方法  在实例化的时候 会自动调用
    def __init__(self, name, age):
        # 创建对象属性
        self.name = name
        self.age = age

    def speak(self):
        print(f'我的名字叫:{self.name}, 我今年:{self.age}岁了')


t = Test('lucky', 18)
t.speak()

lisi = Test('张三', 20)
lisi.speak()