# 类的创建 使用class  名字  首字母大写  多个单词每个单词的首字母都大写 大驼峰命名规则
class Test:
    # 定义一个属性 类属性
    name = 'lucky'
    age = 18
    # 定义一个方法  函数的知识在这都一样
    # 类的方法内部 想要调用属性和方法呢
    # self 就是当前外部调用的对象  也就是说哪个对象调用的 self就是谁
    def speak(self):
        # 内部调用属性
        print(self.name, self.age)
        # 调用方法
        self.run()
        print('内部对象', self)

        # print('lucky is a good man')

    def run(self):
        print('run方法')

t = Test()
# t.name
# t.age
t.speak()
print('外部对象t1', t)
# t.run()
t2 = Test()
t2.speak()
print('外部对象t2', t2)

