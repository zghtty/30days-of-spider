# s = '{"name": "alex", "hobby": ["妹子", "妹子", "妹子"]}'
# # 未来从网站服务器上获取到的东西就是字符串
# """ html -> 下节课lucky
# <!DOCTYPE html>
# <html lang="en">
# <head>
#     <meta charset="UTF-8">
#     <title>Title</title>
# </head>
# <body>
#     樵夫....
# </body>
# </html>
# """
# # 第二种格式: -> json -> dict
# # '{"name": "alex", "hobby": ["妹子", "妹子", "妹子"]}'
# # '["妹子", "妹子", "妹子"]'
#
# # python中有一个叫json的模块. 可以帮你完成 str -> dict
# #
# import json
# # str -> dict/list
# dic = json.loads(s)
# print(dic)
# print(type(dic))
#
# print(dic['hobby'][2])

# import json
#
# s = '[11,22,33]'
# lst = json.loads(s)
# print(lst)
# for item in lst:
#     print(item)

# dic = {
#     "examPointType": True,
#     "practiceType": False,
#     "questionType": None,
#     "sign":"jz1",
#     "subsign":"8cc80ffb9a4a5c114953",
#     "top":"100",
# }
# import json
# # 需要想办法把python的字典转化成json字符串
# s = json.dumps(dic)
# print(s)
# print(type(s))


# 总结:
# json.loads()   把字符串转化成字典
# json.dumps()   把字典转化成字符串

import json
# # 坑: 在javascript中的json是没有空格的.
# dic = {"name":"alex", "age":18}
# print(json.dumps(dic, separators=(",", ":")))  # 解决处理出来的字符串中多余的空格问题

# # 乱码的问题
# dic = {"name":"樵夫", "age":18}
# print(json.dumps(dic))
#
# # {"name": "\u6a35\u592b", "age": 18}

s = '{"name": "\u6a35\u592b", "age": 18}'

print(json.loads(s))

