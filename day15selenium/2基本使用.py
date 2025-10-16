from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get('https://www.gushiwen.cn/')
# 查找id为txtKey的节点
txtKey = driver.find_element(By.ID, 'txtKey')
# txtKey = driver.find_element(By.ID, 'txtKeyaa')
# print(txtKey)

# 向搜索框中输入搜索内容
# txtKey.send_keys('唐诗')
# 查找当前搜索按钮  用xpath的方式
# search = driver.find_element(By.XPATH, '/html/body/div[1]/div/div[2]/div[2]/div[1]/form/input[3]')
# search.submit()  # 点击 进行搜索

# 查找当前所有的超链接
# a_list = driver.find_elements(By.TAG_NAME, 'a')
# print(a_list)
# for a in a_list:
#     print(a)

# 获取页面源代码
print(driver.page_source)

