import requests

url = 'http://www.baidu.com'
# 发起get请求
response = requests.get(url)
# print(response)
# 打印响应状态码
# print(response.status_code)
# 默认编码
# print(response.encoding)
# 获取访问的url
# print(response.url)
# 获取请求头
# print(response.request.headers)
# print(response.ok)
# 获取响应的json数据（如果返回的数据类型不是json  则报错）
# print(response.json())
# 获取响应内容为bytes的类型
# print(response.content)
# print(response.content.decode())
# print(response.content.decode('UTF-8'))  # UTF-8/GBK
# 返回字符串类型
response.encoding = 'UTF-8'
print(response.text)