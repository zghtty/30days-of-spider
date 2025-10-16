import re

# 返回列表  匹配所有
# print(re.findall('[a-z]', 'abcdefg'))

# 贪婪
Str = "<b>加粗标签1</b><b>加粗标签2</b><b>加粗标签3</b>"
# Str = "<b>加粗标签1</b><b>加粗标签2</b><b></b>"
# 匹配所有的b标签
# print(re.findall('<b>.*</b>', Str))
# print(re.findall('<b>.+</b>', Str))


# 非贪婪
# print(re.findall('<b>.*?</b>', Str))
# print(re.findall('<b>.+?</b>', Str))

Str = "<b>加粗标签1</b></b>"
# print(re.findall('<b>.*?</b>', Str))
print(re.findall('<b>.*</b>', Str))


