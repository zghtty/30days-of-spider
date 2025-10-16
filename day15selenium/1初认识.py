import time

from selenium import webdriver


# 实例化
driver = webdriver.Chrome()
# 访问网址
driver.get('http://www.baidu.com')
# 退出浏览器
driver.quit()