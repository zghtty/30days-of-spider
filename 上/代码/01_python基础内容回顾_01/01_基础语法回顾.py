# a = 10
# a += 10
# print(a)

# # 重修python基础..
# name = "周杰伦"
# print(name)  # ???
# print("name")  # 为什么不是周杰伦

# a = 10
# b = "a" + 1  # "a" 和 a 不是一个东西...
# print(b)

# 条件判断..
"""
if 你需要的:
    存起来
else:
    continue
"""
# 有的数据是我需要的. 有的是我不需要的. 我该怎么办?
# 大胆一点. 当你需要判断的时候. 首选if...

# data = {}  # 数据里面有东西就是True, 没东西就是False
# if data:
#     存起来
# else:
#     拜拜

# 基础数据类型中. 所有描述为空的都是False, 其他的都是True
# 0, "", [], {}, set(), tuple(), None, False


# # 模拟爬虫
# 提取器1 = "可以提取数据"
# 提取器2 = "可以提取数据"
#
# data = 提取器1.获取数据()
#
# if data:
#     存起来
# else:
#     data = 提取器2.获取数据()
#     存起来

# while True:
#     数据 = 爬取数据()
#     if 数据:
#         break
#     time.sleep(1)
#

# while True:
#     数据 = 爬取数据()
#     if not 数据:
#         time.sleep(1)
#         continue
#     存储数据....
#     break

# print(bool(0))
# print(bool(""))
# print(bool([]))
# print(bool({}))
# print(bool(set()))
# print(bool(tuple()))
# print(bool(None))
