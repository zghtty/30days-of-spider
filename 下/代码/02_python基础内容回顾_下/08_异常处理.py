# 异常是程序运行过程中出现的错误(不是你写代码写错了)
# 下面这个不叫异常. 叫瞎写..
# SyntaxError: invalid syntax

# # 爬虫领域: 访问次数过多. 服务器压力过大.网络连接失败. 程序产生了错误
# print(1/0)   # 如果程序出错了. 没人管. 程序会中断
# # 不希望程序中断. 希望程序在出现错误之后. 可以自我反省. 继续运行
# print("我爱你")

""""
python处理异常的语法:
try:
    生活当中干活. 犯事儿...
except Exception as e:
    所有错误

继续....

"""

# try:
#     lst = []
#     print(lst[999])
# except Exception as e:
#     print("出错了")
#
# # 程序可以继续运行
# print("我爱你")

# import time
# f = open("log.txt", mode="w", encoding="utf-8")
# flag = False
# # 某一页错了
# for i in range(10):
#     try:
#         print("发送请求, 获取服务器返回的东西")
#         flag = True
#         break  # 什么时候成功了. 什么时候结束
#         # return
#     except Exception as e:
#         print("出错了", e)
#     time.sleep(1)
#
# if not flag:
#     # url 记录在日志中...  logging模块,
#     f.write("xxxxurl 访问10次失败\n")
#     pass

# import traceback
# try:
#     print(1/0)
# except Exception as e:
#     print(traceback.format_exc())  # 可以看到完整错误信息, 程序不中断.
#
# print("我爱你")
