from selenium.webdriver import Chrome
import time
from selenium.webdriver.common.by import By

driver = Chrome()
driver.get('https://www.gushiwen.cn/')
time.sleep(1)
# 查找我的按钮
mine = driver.find_element(By.XPATH, '/html/body/div[1]/div/div[2]/div[1]/a[6]')
# 点击我的
mine.click()

# 输入登陆的信息
email = driver.find_element(By.XPATH, '//*[@id="email"]')
email.send_keys('793390457@qq.com')
pwd = driver.find_element(By.XPATH, '//*[@id="pwd"]')
pwd.send_keys('xlg17346570232')
code = driver.find_element(By.XPATH, '//*[@id="code"]')
code.send_keys('1234')
# 找到验证节点 并截取验证码图片
code = driver.find_element(By.ID, 'imgCode').screenshot('code.png')
# 点击登陆
# driver.find_element(By.XPATH, '//*[@id="denglu"]').submit()
