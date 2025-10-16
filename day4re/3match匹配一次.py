import re


# 只匹配一次  和search的区别为 match必须从第一位开始进行匹配 相当于正则前有^
# 获取里面的值使用group
# print(re.match('a', 'abcde'))
# print(re.match('a', 'bacde'))
# print(re.match('a', 'bacde'))
# print(re.match('1[3-9]\d{9}$', '18826123678'))
print(re.match('1[3-9]\d{9}$', '18826123678123'))
