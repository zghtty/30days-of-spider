import base64
import json
import requests
from selenium.webdriver import Chrome
import time
from selenium.webdriver.common.by import By
import json

def base64_api(uname, pwd, img, typeid):
    with open(img, 'rb') as f:
        base64_data = base64.b64encode(f.read())
        b64 = base64_data.decode()
    data = {"username": uname, "password": pwd, "typeid": typeid, "image": b64}
    result = json.loads(requests.post("http://api.ttshitu.com/predict", json=data).text)
    if result['success']:
        return result["data"]["result"]
    else:
        #！！！！！！！注意：返回 人工不足等 错误情况 请加逻辑处理防止脚本卡死 继续重新 识别
        return result["message"]
    return ""


if __name__ == "__main__":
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
    # 找到验证节点 并截取验证码图片
    driver.find_element(By.ID, 'imgCode').screenshot('code.png')
    # 打码平台进行识别
    img_path = "./code.png"
    result = base64_api(uname='luckyboyxlg', pwd='17346570232', img=img_path, typeid=3)
    print(result)
    code.send_keys(result)

    # 点击登陆
    driver.find_element(By.XPATH, '//*[@id="denglu"]').submit()

    # 登陆以后获取cookie
    cookies = driver.get_cookies()

    # 写入到文件中
    with open('gsw.txt', 'w', encoding="UTF-8") as f:
        f.write(json.dumps(cookies))

