import re


Str = """
<a href="http://www.baidu.com">百度</a>
<a href="http://www.taobao.com">淘
宝</a>
<A href="http://www.sina.com">新浪</A>
<b>加粗标签</b>
"""
# 匹配除所有的超链接a
# print(re.findall('<a href=".*?">.*?</a>', Str))
# 修正符 re.I  不区分大小写  re.S  使.可以匹配换行符  也就是.*?无敌存在
# print(re.findall('<a href=".*?">.*?</a>', Str, re.I))
# print(re.findall('<a href=".*?">.*?</a>', Str, re.I|re.S))
# print(re.findall('<[aA] href=".*?">.*?</[Aa]>', Str, re.S))


# 只要超链接
# print(re.findall('<a href="(.*?)">.*?</a>', Str, re.S|re.I))
# print(re.findall('<a href="(.*?)">(.*?)</a>', Str, re.S|re.I))
# print(re.findall('(<a href="(.*?)">(.*?)</a>)', Str, re.S|re.I))



