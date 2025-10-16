import re

# 返回迭代器  匹配所有 和findall一样 只是返回类型不同
# print(re.findall('[a-z]', 'abcdefg'))
res = re.finditer('[a-z]', 'abcdefg')
# print(res)
# print(next(res).group())

for o in res:
    print(o.group())




