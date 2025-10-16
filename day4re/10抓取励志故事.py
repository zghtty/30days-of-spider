import re


with open('./素材/励志故事_阅读文章网_情感文章_美文故事_散文欣赏——三读书堂.html', 'r', encoding='UTF-8') as f:
    data = f.read()

List = re.findall('<li class="blogs_list">(.*?)</li>', data, re.S)
# print(List)
for l in List:
    title = re.search('<h2>(.*?)</h2>', l).groups(1)[0]
    info = re.search('<p>(.*?)</p>', l).groups(1)[0]
    print(title, info)

("'f'(.*?)\"'")