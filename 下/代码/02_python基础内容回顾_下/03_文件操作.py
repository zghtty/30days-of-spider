
# 所有的文件读写离不开open
# open(路径, mode="模式", encoding="utf-8")
# mode:
#   1. r, read只读. 只能读. 不能写
#   2. w, write只写. 值能写, 不能读.
#   3. a, 追加写. 在文件末尾写入内容
#   4. 带b的,  处理非文本文件
# encoding: 编码
#   读取文件的时候. 文件中的内容是被编码的
#       你希望得到的是, 已经解码之后的东西了.
#       此时编码.open会自动根据你给的这个编码进行解码
#   写入文件的时候. 程序里有的是字符串.
#       写入文件之前,肯定是希望帮你进行编码操作的
#       此时编码.open会自动的帮你编码操作.#
#   给了encoding. 处理的就是字符串.

# # 读文件
# f = open("葫芦娃.txt", mode="r", encoding="utf-8")
# # s = f.read()  # 全读.
#
# # 读文件的最好的方案
# for line in f:
#     # print在每一行打印之后. 都会帮你增加一个换行 -> 不要管它
#     # 在文件中每一行的末尾, 有一个换行符
#     line = line.strip()  # 最好的方案
#     print(line)   # 没用

# # 写文件
# # w模式.如果文件存在. 清空. 如果文件不存在. 创建
# f = open("樵夫哈哈哈.txt", mode="w", encoding="utf-8")
# f.write("你好\n")
# f.write("我好")
# f.write("\n")
# f.write("大家好")

# 带b的, 读写的是字节. 处理非文本文件. 图片, 音频, 视频.
# 从网页上下载了一张图片
# bs = b''
# f = open("樵夫.png", mode="wb")
# f.write(bs)

# # 复制一个文件
# f1 = open("abc.jpg", mode="rb")
# f2 = open("d:/hehe.jpg", mode="wb")
# f2.write(f1.read())
#
# # 总忘记关闭
# f1.close()
# f2.close()
#                                   下面一行代码和当前行代码是一行.
# with open("abc.jpg", mode="rb") as f1,\
#         open("haha.jpg", mode="wb") as f2:
#     bs = f1.read()
#     f2.write(bs)

# # 坑, 深坑, 大坑. 巨坑
# lst = ['樵夫', "lucky", "沛齐", "alex", "sb"]
# # with open("老师.txt", mode="w", encoding="utf-8") as f:  # 打开文件
# #     for item in lst:  # 循环每一个
# #         f.write(item)  # 写入内容
#
# # 创建 樵夫.txt,lucky.txt, 沛齐.txt
# for item in lst:
#     with open(f"{item}.txt", mode="w", encoding="utf-8") as f:
#         pass

