# 类的创建 使用class  名字  首字母大写  多个单词每个单词的首字母都大写 大驼峰命名规则
class Test:
    # 定义一个属性 类属性
    name = 'lucky'
    # 定义一个方法  函数的知识在这都一样
    # 在实例化调用的使用  对象会自动传递参数
    def speak(self):
        print('lucky is a good man')

# Test类实例化多个对象
t1 = Test()
t2 = Test()
# 调用当前俩个对象里面的属性
print(t1.name, t2.name)
# 调用当前俩个对象里面的方法
t1.speak()
t2.speak()
