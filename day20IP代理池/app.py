'''
获取可用ip的接口文件
pip install flask
'''
from flask import Flask
from proxy_ip import  ProxyIP

# 创建flask对象
app = Flask(__name__)

# 域名/ip/ip/
# 127.0.0.1:5000
@app.route('/')
def index():
    # 实例化IP处理类
    pro_ip = ProxyIP()
    ip = pro_ip.get_ip()  # 获取可用ip
    if ip:
        return ip
    return '当前无可用ip'


# 启动函数
def run():
    app.run()


if __name__ == '__main__':
    app.run()