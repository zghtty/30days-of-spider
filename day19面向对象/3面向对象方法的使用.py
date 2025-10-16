# 类的创建 使用class  名字  首字母大写  多个单词每个单词的首字母都大写 大驼峰命名规则
class Test:
    # 定义一个属性 类属性
    name = 'lucky'
    # 定义一个方法  函数的知识在这都一样
    # 在实例化调用的使用  对象会自动传递参数
    def speak1(self):
        print('lucky is a good man')

    def speak2(self, name, age):
        print(name, age)

    def speak3(self, *args, **kwargs):
        print(args, kwargs)

# 实例化调用
t = Test()
t.speak3('lucky', 18, sex="man")