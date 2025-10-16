class A:
# class A(object):  # 当前写法和第一行的是一样的  没合适的类就基础object类
    money = 500000
    def speak(self):
        print(f'我有 {self.money} 元')


"""
class 类名(父类名称):
    pass
"""

class B(A):
    # 重写
    def speak(self):
        # print('B类中的speak')
        super().speak()   # 重新调用父类中的speak方法
b = B()
# print(b.money)
b.speak()