# random -> 随机
import random
# import uuid

# print(random.randint(1, 5))
# print(random.uniform(1, 3))  # 随机小数
# print(str(uuid.uuid4()).replace("-", ""))  # 永久不重复.

import time
# 1672415546600.8754    # 秒
# 1672415582725  # 毫秒
# 1672415626786
# print(time.time())  # 时间戳, 用数字来描述一个时间点
# print(int(time.time() * 1000))  # 模拟前端浏览器

# print("哈哈哈")
# time.sleep(1)  # 睡眠. 让程序暂停1秒钟
# print("呵呵呵呵")

# while 1:
#     print("我爱你")
#     time.sleep(1)  # 降低爬取频率

# os模块  -> 和你操作系统相关
import os

# r = os.path.join("a", "b", "c")  # 路径拼接
# print(r)  # a\b\c    \ window默认的文件路径分隔符
#
# # 推荐大家使用路径的时候. 都用/ 没有转义字符的烦恼
# # "a/n/t"

# # 判断文件是否存在
# r = os.path.exists("a/haha.py")
# print(r)

# 创建文件夹 -> 一次性创建多级目录
# os.makedirs("樵夫/lucky/沛齐")

# # 总结. 正确创建文件夹的逻辑:
# path = "xxx/xxx"
# if not os.path.exists(path):  # 先判断
#     os.makedirs(path)  # 再创建
# # open() 只能帮你造文件. 不能造文件夹
# open("xxx/xxx/xxxx.txt", mode="w")

# os还可以帮你执行命令行程序
# os.system("dir")  # 无法正确显示中文. 正确的运行了该命令
# r = os.popen("dir")  # 运行该命令
# print(r.read())  # 打印出运行结果

