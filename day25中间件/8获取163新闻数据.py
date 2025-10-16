from selenium import webdriver
import time
from selenium.webdriver.common.by import By

# 将滚动条拖拽到底部  然后点击加载更增多  直到加载完所有数据
def scroll_window(driver, stop_length, step_length):
    while True:
        if stop_length - step_length <= 0:
            break
        # 使用js代码进行下拉
        driver.execute_script(f'window.scrollBy(0, {step_length})')
        stop_length -= step_length
        time.sleep(0.5)

if __name__ == '__main__':
    driver = webdriver.Chrome()
    driver.get('https://news.163.com/')
    for i in range(1, 6):
        # 每次滚动距离
        step_length = 2000
        # 滚动停止的距离
        stop_length = 30000
        scroll_window(driver, stop_length, step_length)
        # 点击加载更多
        more = driver.find_element(By.XPATH, '//*[@id="index2016_wrap"]/div[3]/div[2]/div[3]/div[2]/div[5]/div/a[3]')
        # more.click()
        driver.execute_script('arguments[0].click();', more)
        print(f'第{i}次点击')
        # 获取页面所有数据
        print(driver.page_source)