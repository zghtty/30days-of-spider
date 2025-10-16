import requests

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36',
    'Cookie': 'GUID=d1df4ef9-8ab5-4e58-ad5f-27bdd6d1f160; Hm_lvt_9793f42b498361373512340937deb2a0=1675431134; sajssdk_2015_cross_new_user=1; __bid_n=186177a47d2b0a47204207; FPTOKEN=49W1ntSMu0wk1JMmemarxvVrxZtOO2sQ1G0D8KYAGeWtavCBMz53SltfdsLKjxcZwLeP3Xj8sb6QCJhEC7t4piN9M3tsN/DcC+5DrQG3smY+PwIlEQ2XwcK5GsT8i5oRf6BcVwLxANY6BMDPBSitpE0MooiIYc+ze+fYk/YJap19GhRLVrDgQArubcTeUmqxuDBTIElHOTvW73ZhJgDfcSug2NMTE0ibGfx58J3eEdjE5d2bFQugoTI9K18b4Ri1D61WuLVnpb8F9HODzHmx48Zuvxf0lomYDosMOT/ZaSA7dqjvMAqWpofIFdcqE90Roy3izeVUEznNpaB2m06R8pmM+kVG0vARIaBK7jLoO0E/4WelkuYRqen6LbEsAun14yy1zCfA3GjxUMUr+yOOUzjOBWimsLjky7QeWRDfbsuoStQY0tMGxYzecxRftZSn|q8UzG+8f7ICZ8GhKuAvGLvZkWHAUI4iShGTXuk6N6Mk=|10|f7ad5e6f5fbbe36dde0c22bd048477e8; accessToken=avatarUrl%3Dhttps%253A%252F%252Fcdn.static.17k.com%252Fuser%252Favatar%252F18%252F98%252F90%252F96139098.jpg-88x88%253Fv%253D1650527904000%26id%3D96139098%26nickname%3D%25E4%25B9%25A6%25E5%258F%258BqYx51ZhI1%26e%3D1690983398%26s%3D9de268012ee315cf; c_channel=0; c_csc=web; sensorsdata2015jssdkcross=%7B%22distinct_id%22%3A%2296139098%22%2C%22%24device_id%22%3A%22186177a455217-018381eec33548-26021051-1024000-186177a455814a%22%2C%22props%22%3A%7B%22%24latest_traffic_source_type%22%3A%22%E7%9B%B4%E6%8E%A5%E6%B5%81%E9%87%8F%22%2C%22%24latest_referrer%22%3A%22%22%2C%22%24latest_referrer_host%22%3A%22%22%2C%22%24latest_search_keyword%22%3A%22%E6%9C%AA%E5%8F%96%E5%88%B0%E5%80%BC_%E7%9B%B4%E6%8E%A5%E6%89%93%E5%BC%80%22%7D%2C%22first_id%22%3A%22d1df4ef9-8ab5-4e58-ad5f-27bdd6d1f160%22%7D; Hm_lpvt_9793f42b498361373512340937deb2a0=1675431495'
}
url = 'https://user.17k.com/ck/user/myInfo/96139098?bindInfo=1&appKey=2406394919'
res = requests.get(url, headers=headers)
print(res.json())

