from selenium import webdriver
import json


driver = webdriver.Chrome()
driver.get('https://so.gushiwen.cn/user/login.aspx?from=http://so.gushiwen.cn/user/collect.aspx')

# 获取存入文件中的cookie
with open('gsw.txt', 'r') as f:
    cookies = json.loads(f.read())

# print(data)
# cookie循环添加到selenium中
for cookie in cookies:
    # print(cookie)
    driver.add_cookie(cookie)

# 刷新浏览器
driver.refresh()
# 进入我的
driver.get('https://so.gushiwen.cn/user/collect.aspx')
