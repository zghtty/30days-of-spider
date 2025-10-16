# 类的创建 使用class  名字  首字母大写  多个单词每个单词的首字母都大写 大驼峰命名规则
class Test:
    # 定义一个属性 类属性
    name = 'lucky'
    age = 18
    def speak(self):
        # print(self.name, self.age)
        # print('内部对象', self)
        # 在类的内部使用对象创建对象属性
        self.height = '2米'
        # print(self.sex)  # 在类的内部调用对象属性 sex


t = Test()
# 通过对象创建的属性为对象属性 只存在当前对象中  在对象类的内部和对象都能获取
t.sex = 'man'
print(t.name, t.age, t.sex)
t.speak()  # 调用speak方法 给当前对象 创建了一个名为height的对象属性
print(t.height)  # 调用类的内部的对象创建的对象属性 height

t2 = Test()
# print(t2.sex)  # 报错 因为t2没有sex属性
t2.speak()
print(t2.height)  # 调用类的内部的对象创建的对象属性 height

# 打印t1 和 t2 对象内部有哪些东西
# print('t', t.__dict__)
# print('t2', t2.__dict__)

# print(Test.__dict__)

# 外部在创建一个name属性
# 在调用的时候 会优先去对象内部去找 找到则调用 如果对象没有 则取类中查找  差找不到则报错 查找到了 则返回
t.name = '外部创建的name属性'
# print(t.name)

# 类中和对象的关系   对象和类中的属性是引用关系  我只有对类中的属性和方法具有使用权利
# 而没有修改权利

print(t.name)
del t.name
print(t.name)
del t.name

