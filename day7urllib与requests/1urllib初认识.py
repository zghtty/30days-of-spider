import urllib.request
# 了解！！！！！！！！！！！
url = 'http://www.baidu.com'
response = urllib.request.urlopen(url)
print(response)
# 打印状态码
print(response.getcode())
# 获取请求的url
print(response.geturl())
# 获取响应内容
# print(response.read())
print(response.read().decode('UTF-8'))


