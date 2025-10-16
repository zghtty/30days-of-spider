import base64
import json
import requests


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
    session = requests.Session()
    # 对验证码进行下载
    url = 'https://so.gushiwen.cn/RandCode.ashx'
    res = session.get(url)
    with open('yzm.jpg', 'wb') as f:
        f.write(res.content)
    # 识别验证码
    img_path = "./yzm.jpg"
    result = base64_api(uname='luckyboyxlg', pwd='17346570232', img=img_path, typeid=3)
    # print(result)
    # 开始进行模拟登陆
    headers = {
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36',
        'referer': 'https://so.gushiwen.cn/user/login.aspx?from=http://so.gushiwen.cn/user/collect.aspx'
    }
    data = {
        '__VIEWSTATE': 'jCBCra0OizbfPOkkaq8AZq63uZiPE/sE/FRvIRQ/OU2U41waB87FQZOiC3LJYmcK4RQFA0qAqOueMPbLgAGaKuStZmqh7Fpbpe3oRc81IYfUtFwcE0qH0MXg4LY69710V4JPmbTfMYPsDXHvdCy3lYV8ddo=',
       '__VIEWSTATEGENERATOR': 'C93BE1AE',
        'from': 'http://so.gushiwen.cn/user/collect.aspx',
        'email': '793390457@qq.com',
        'pwd': '17346570232',
        'code': result,
        'denglu': '登录'
    }
    url = 'https://so.gushiwen.cn/user/login.aspx?from=http%3a%2f%2fso.gushiwen.cn%2fuser%2fcollect.aspx'
    res = session.post(url, headers=headers, data=data)
    print(res.content.decode())
