# # tuple  -> 元组, 特点是不可变.
# t = (1, 2, 3, 4, 5)
# t1 = (1, )  # 如果元组只有一项数据...末尾必须有,
#
# print(t1)

# 自动解构 unpack
# a = 1, 2
# print(a)
# print(type(a))
# a, b = (1, 2)  # 解包
# print(a)
# print(b)

# lst = [11, 22, 33, 44]
# # 这里隐含着unpack的过程
# for index, item in enumerate(lst):
#     print(index, item)

# # 解包的时候必须保证, 变量的个数和数据的个数相同
# a, b, c, d = 1, 2, 3
# print(a, b)

# # set集合 -> 不重复
# s = set()
# s.add("周杰伦")
# s.add("昆凌")
# s.add("王力宏")
# s.add("周杰伦")
# print(s)

# lst = [11, 22, 33, 44, 11, 22, 33]
# result = set(lst)
# print(result)

s = set()  # 所有不重复的名字
while 1:
    # 请输入所有人的名字, 重复的不进行添加
    name = input("请输入你的名字:")
    s_len = len(s)  # 计算长度
    s.add(name)  # 执行增加
    new_len = len(s)  # 计算新长度
    if s_len == new_len:
        print("重复的")
    else:
        print("不重复的")
