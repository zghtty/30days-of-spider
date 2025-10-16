import requests

# 图片url
url = 'https://img1.baidu.com/it/u=2105079319,591796640&fm=253&fmt=auto&app=138&f=JPEG?w=500&h=889'

res = requests.get(url)
# print(res)
# print(res.content)

# 抓取图片输入 写入图片中
with open('dlrb.jpg', 'wb') as f:
    f.write(res.content)