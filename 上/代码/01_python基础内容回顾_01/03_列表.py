# lst = [] #  lst = list()
# # 列表不同于字符串. 它是在原有的基础上进行操作的.
# # 增加数据(强制要求你会)
# lst.append("周杰伦")
# lst.append("昆凌")
# lst.append("王新玲")
#
# print(lst)
#
# lst.insert(2, "樵夫")
# print(lst)

# lst1 = ["张无忌", "张翠山"]
# lst2 = ["张三丰", "张三"]
# lst1.extend(lst2)  # 合并两个列表
# print(lst1)

# lst = ['张无忌', '张翠山', '张三丰', '张三']
# lst[1] = "樵夫"  # 用索引重新指定数据即可

# # 删除数据
# lst = ['张无忌', "李嘉诚", "李嘉欣", '张翠山', '张三丰', '张三']
# # lst.pop(1) # 用索引删除
# # print(lst)
#
# # lst.remove("张翠山")  # 指定你要删除的元素
# # print(lst)
#
# for item in lst[:]:  # 循环列表的同时, 想要删除列表中的内容. 用切片整体切下来
#     if item.startswith("张"):
#         lst.remove(item)
# print(lst)

# # range() 用来数数的.
# for i in range(10):  # 0-9
#     print(i)

# for i in range(10, 20):  # 10-19
#     print(i)

# for i in range(1, 10, 3):  # 1 4 7
#     print(i)

# for i in range(1, 11):
#     # 更换页码
#     url = f"http://www.baidu.com/page={i}"  # 自动帮你str(i)
#     print("爬取一页的数据", url)


# # 把lst中每一项数据增加10
# lst = [11, 22, 33, 44, 55]
# for i in range(len(lst)):  # 可以循环出列表的索引
#     # print(item + 10)
#     item = lst[i]  # 通过索引获取数据
#     lst[i] = item + 10  # 修改需要索引.
# print(lst)

# # enumerate()
# lst = [11, 22, 33, 44, 55]
# for i, item in enumerate(lst):
#     lst[i] = item + 10
# print(lst)
