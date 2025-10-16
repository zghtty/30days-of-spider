from bs4 import BeautifulSoup

soup = BeautifulSoup(open('./素材/豆瓣.html', 'r', encoding='UTF-8'), 'lxml')
# print(type(soup))   #  <class 'bs4.BeautifulSoup'>
# print(soup)
# 获取页面中的第一个div标签
# print(soup.div)
# print(soup.img)
# print(soup.a)
# print(type(soup.a))
# print(soup.abcd)
# soup.标签是soup.find的简写
# print(soup.find('div'))
# print(soup.find('img'))
# 获取节点对象标签有哪些属性
# print(soup.div.attrs)
# print(soup.div.attrs['id'])
# print(soup.div['id'])
# print(soup.div.attrs['class'])
# print(soup.title)  #  <title>新书速递</title>
# print(type(str(soup.title)))
# print(soup.title.string)  # 新书速递
# print(soup.title.text)  # 新书速递
# print(soup.title.get_text())  # 新书速递

# print(soup.div.string)  # None
# print(repr(soup.div.text))  # 等同于get_text()
# print(repr(soup.div.get_text()))


# find
# print(soup.find('div', attrs={'class': "grid-12-12 clearfix"}))
# print(soup.find('div', id='top-nav-appintro', class_="more-items"))
# print(soup.find('div', attrs={'id': "top-nav-appintro", 'class': 'more-items'}))
# print(soup.find('div', class_="grid-12-12 clearfix"))  # 注意class为关键字 需要添加下划线
# print(soup.find('div', class_="grid-12-12 clearfixxxxx")) # None

# 获取超链接
# print(soup.find('a', class_="cover"))
# 获取当前class为cover超链接里面的图片
# print(soup.find('a', class_="cover").img)
# print(soup.find('a', class_="cover").find('img'))  # 等同于上面.img
# print(soup.find('a', class_="cover").img.attrs)
# print(soup.find('a', class_="cover").img.attrs['src'])
# print(soup.find('a', class_="cover").img['src'])
# print(soup.find('a', class_="cover").find('img').attrs)
# print(soup.find('a', class_="cover").find('img').attrs['src'])
# print(soup.find('a', class_="cover").find('img')['src'])


# print(soup.find('a', class_="cover").img)
# print(type(soup.find('a', class_="cover").img))
# with open('img.html', 'w', encoding='UTF-8') as f:
    # 需要类型转换  转换为字符串
    # f.write(str(soup.find('a', class_="cover").img))


# 简介
# info = soup.find('p', class_="color-gray")
# print(info)
# print(info.text)
# print(repr(info.text))
# print(next(info.strings))
# print(repr(soup.div.text))  # 等同于get_text()
# print(list(soup.div.strings))  # 等同于text和get_text()  返回的是生成器
# print(list(soup.div.stripped_strings))  #  返回的是生成器  去处空白符

# print(info)
# print(info.prettify())  # 格式化（更加美观）

# 获取多个
# 获取所有封面的超链接
# print(soup.find_all('a', class_="cover"))
# print(soup.findAll('a', class_="cover"))
# print(soup.find_all('img'))
# print(soup.find_all('img')[0:2])  # 只获取前俩个
# print(soup.find_all('img', limit=2))  # 只获取前俩个
# print(soup.find_all(['a', 'h2']))  # 获取a和h2的节点


# select 选择器
# print(soup.select('.more-items'))
# print(soup.select('h2'))
# print(soup.select('ul[class="cover-col-4 clearfix"]'))
# print(soup.select('ul[class="cover-col-4 clearfix"]>li'))
# print(soup.select('ul[class="cover-col-4 clearfix"]>li>a'))
# print(soup.select('ul[class="cover-col-4 clearfix"]>li>a>img'))
# print(soup.select('ul[class="cover-col-4 clearfix"] img'))
# print(soup.select('ul[class="cover-col-4 clearfix"] div[class="detail-frame"]'))
# print(soup.select('ul[class="cover-col-4 clearfix"] div[class="detail-frame"]')[0].text)
# print(soup.select('ul[class="cover-col-4 clearfix"] div[class="detail-frame"]')[0].stripped_strings)
# print(list(soup.select('ul[class="cover-col-4 clearfix"] div[class="detail-frame"]')[0].stripped_strings))


# 配合正则使用
import re
# 获取文字中包含离开的内容
# print(soup.find(text=re.compile('离开')))
# print(type(re.compile('离开')))










