#
# def func():
#     print("你好")
#
# def func2():
#     print("你太好了")
#
# def func3():
#     print("吼吼吼")
def func():
    pass


# 这段代码是我的测试代码. 并不是给其他人用的.
# __name__ 如果是被右键-> run 运行.
#  它的值是: __main__
# 如果该文件作为模块被导入. __name__ => 模块名
if __name__ == '__main__':
    # 当前py文件作为项目的启动文件时. 它里面的代码才会被运行
    # 程序的入口
    print("我叫赛利亚. ")
