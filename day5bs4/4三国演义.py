from bs4 import BeautifulSoup

soup = BeautifulSoup(open('./素材/三国演义.html', 'r', encoding='UTF-8'), 'lxml')
# print(soup)
# 获取所有回合
# a_list = soup.select('div[class="book-mulu"]>ul>li>a')
a_list = soup.select('div[class="book-mulu"] a')
# print(a_list)
for a in a_list:
    # print(a.string)
    # print(a.attrs)
    print(a.attrs['href'])