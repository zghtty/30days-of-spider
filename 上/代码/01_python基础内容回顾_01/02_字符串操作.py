# s = 'abc'
# s = "abc"
# s = '''abc'''
# s = """abc"""

# 帮我打印 周杰伦说: "我爱昆凌"
# \"  =>  "
# \\  => \
# print("周杰伦说: \"我爱昆凌\"")
# print('周杰伦说: "我爱昆凌"')

# # 格式化
# name = "周杰伦"
# wife = "昆凌"
#
# s = "%s的老婆是%s" % (name, wife)
# s2 = "{}的老婆是{}".format(name, wife)
# s3 = f"{name}的老婆是{wife + name}"  # f-string 推荐这个.
# print(s)
# print(s2)
# print(s3)

# # 索引和切片
# # 索引从0开始, 反着取从-1开始
# # 索引0 1 2 3 4 5 6 7 8 9
# s = "明天我上午不上班嘿嘿嘿"
# print(s[5])
# print(s[-4])

# 切片的规则,  从xxx到xxxx. 后面的这个位置取不到.
# print(s[3: 5])

# print(s[::-1])  # 把字符串翻转过来.

# 重要....
# print(s[2:])   # 前两个我不需要..


# strip, split, replace, join, startswith
# # strip(), 可以去掉字符串左右两端的空白(空格, 换行符\n, 回车符\r, 制表符\t)
# s = "  \n\r\t    阿萨德加大加肥SaaS看两架飞机啊   发    "
# s = s.strip()  # 字符串是不可变的数据类型. 你所有的操作都是返回给你一个新的字符串.
# print(s)
# # s.stript()  # 拉出去枪毙5分钟....

# split() 对字符串进行切割. 默认是用(空白切割) 切割出来的东西会放入列表中...
# s = "001 2022 李茂换太子         128000"
# print(s.split())  # 默认用空白切割
# s = "alex_sb_樵夫_sb_沛齐"
# print(s.split("_sb_"))  # 可以指定某个东西切割...


# replace()  用来做字符串替换的
# s = "alex_sb_樵夫_sb_沛齐_sb_lucky"
# print(s.replace("_sb_", ""))  # 进行字符串替换

# # 干掉所有空白.或者你不需要的东西
# s = "\n\r 周 \t 杰         伦\n\r喜欢\t       我"
# print(s)
# s1 = s.replace("\n", "")
# s2 = s1.replace("\t", "")
# s3 = s2.replace("\r", "")
# s4 = s3.replace(" ", "")
# print(s4)

# lst = ["我爱", "昆凌", ", 她很好看", "但是, 她嫁人了. "]
# # 拼接
# s = "".join(lst)
# print(s)

# # startswith() 判断字符串是否以xxxx开头
# s = "张无忌"
# if s.startswith("张"):
#     xxxx

# mac = "123456789010"
# address = ":".join([mac[i:i+2]for i in range(0, len(mac), 2)])
# print(address)
