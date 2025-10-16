import re

# print(re.search('<b>.*?</b>', '<b>加粗1</b>').group())
# print(re.search('<b>.*?</b>', '<b>加粗1</b>').groups())

# print(re.search('<b>(.*?)</b>', '<b>加粗1</b>').group())
# print(re.search('<b>(.*?)</b>', '<b>加粗1</b>').group(0))
# print(re.search('<b>(.*?)</b>', '<b>加粗1</b>').group(1))
# 起名称
print(re.search('<b>(?P<val>.*?)</b>', '<b>加粗1</b>').group('val'))
# 括号中的内容进行返回
# print(re.search('<b>(.*?)</b>', '<b>加粗1</b>').groups())
