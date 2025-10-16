# 数据想要进行传输或者存储
#

# 在内存中使用的是unicode编码
# gbk  中国人的编码  一个中国汉字 -> 2个字节
# utf-8 可变长度的unicode, 一个中国汉字 -> 3个字节

# gbk和utf-8 是不能直接转换的.
# 从网页里拿到的字节如果是gbk, 那么你需要用gbk来处理
# 从网页里拿到的字节如果是utf-8, 那么你需要用utf-8来处理

# # \x两位  1个字节
# s = "我叫樵夫"
# # 转化成gbk看看
# bs = s.encode("gbk")
# print(bs)  # b'\xce\xd2\xbd\xd0\xe9\xd4\xb7\xf2'
#
# bs2 = s.encode("utf-8")
# print(bs2)  # b'\xe6\x88\x91\xe5\x8f\xab\xe6\xa8\xb5\xe5\xa4\xab'


# # 如何将字节转化回. 字符串
# bs = b'\xe6\x88\x91\xe5\x8f\xab\xe6\xa8\xb5\xe5\xa4\xab'
# s = bs.decode("utf-8")
# print(s)

# 以后需要编码的时候. 可以尝试用utf-8  如果utf-8可以. 就用utf-8
# 如果不行. 就换gbk
# 穷举法. 瞎蒙....

# 在网页端. 你能看到它用什么编码的. -> 98% 以上的网页...
# 如果网页上写的utf-8 不可用. 换gbk尝试.
# 如果都不行....极端....
# 按照网页上的编码来进行以下操作.  charset="utf-8"
# 正常的用utf-8处理完.

# # 在打印的时候报错
# s = "xxxxxx"  # 网页的东西.
# # 干掉所有不符合console编码的字符
# s = s.encode("gbk", "ignore").decode("gbk", "ignore")
# print(s)

# encode()  编码 -> 把字符串转化成字节
# decode()  解码 -> 把字节转化成字符串
# unicode -> 内存的编码
# gbk  -> 中国人的编码
# utf-8  -> 全世界的编码
