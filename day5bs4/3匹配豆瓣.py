from bs4 import BeautifulSoup

soup = BeautifulSoup(open('./素材/豆瓣.html', 'r', encoding='UTF-8'), 'lxml')
# print(soup)

# 获取所有图片的src地址
# print(soup.findAll('img'))
# for i in soup.findAll('img'):
    # print(type(i))
    # print(i.attrs)
    # print(i['src'])

# frame = soup.find_all('div', class_="detail-frame")
# print(frame)
# for f in frame:
    # title = f.a.text
    # print(title)
    # print(f.find('p', class_="rating").text)
    # print(f)
    # print(f.find('p', class_='color-gray'))
