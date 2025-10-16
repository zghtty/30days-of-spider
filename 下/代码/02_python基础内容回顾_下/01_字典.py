# dic = {}  # dic = dict()

# # 注意, 字典的key是不能重复的.
# # 在处理字典中的数据的时候. 需要用到key
# dic = {"name": "樵夫", "age": 18, "name": "哈哈哈哈"}
# print(dic)
# # 后存入的key会将之前存储的key的值替换掉..

# 增, 删(不用知道), 改, 查
# dic = {"name": "lucky"}
# # 新增数据
# # dic[key] = value
# # dic['name'] = "樵夫"
# # print(dic)
#
# # 如果key已经存在了. 那么就不执行新增的过程了
# dic.setdefault("name", "樵夫1111111")
# print(dic)

# # 删除
# dic = {"name": "樵夫", "name2": "lucky"}
# # 根据key删除
# dic.pop("name2")
# print(dic)


# dic = {"name": "lucky"}
# # dic[老key] = 新值
# dic['name'] = "樵夫6666"
# print(dic)
#
# # dic[key] = value  # 保存...
#
# # 查询
# dic = {"name": "樵夫"}
# print(dic['name'])  # 在字典中获取数据. 必须通过key
# print(dic.get("name"))  # 通过get()也可以获取到value
# # 区别:
# # 当key不存在的时候. get() 会返回一个None, dict[key]直接报错
# # 我们在大多数情况下是知道key的值的.

# dic = {"name": "樵夫", "age": 18, "hobby": "篮球"}
# # 循环字典的操作不是很常见(切忌, 不要见到字典就循环, 列表是循环最多的)
# for k in dic:  # 直接循环, 可以获取到key
#     print(k, dic[k])

# # 可不可以循环添加字典内容
# lst1 = ["赵本山", "范伟", "王一博"]
# lst2 = ["马大帅", "彪哥", "我不知道"]
#
# # # 需要的数据结果: {"赵本山": "马大帅"}
# # # 1. 笨方法
# # dic = {}
# # for i in range(len(lst1)):
# #     b1 = lst1[i]
# #     b2 = lst2[i]
# #     dic[b1] = b2
# # print(dic)
# # 2. 高级一点的方法
# # dic = {}
# # for k, v in zip(lst1, lst2):
# #     dic[k] = v
# # print(dic)
#
# # # 3. 最高级版本
# # result = dict(zip(lst1, lst2))
# # print(result)
#
# # 需要的数据结果: [{"actor": "赵本山", "zuo": "马大帅"}, {"actor": "范伟"...}, {}]
# result = []
# for i in range(len(lst1)):
#     dic = {}
#     b1 = lst1[i]
#     b2 = lst2[i]
#     dic['actor'] = b1
#     dic['zuo'] = b2
#     result.append(dic)
# print(result)
#
# # 一条语句....不推荐....
# print([{"actory": k, "zuo": v} for k, v in zip(lst1, lst2)])

# 嵌套...
person = {
    "name": "汪峰",
    "age": 55,
    "songs": ["春天里", "北京北京", "挪威的苦咖啡"],
    "wife": {
        "name": "子怡",
        "age": 48,
        "hobby": ["化化妆", "做做头", "跳跳舞"],
        "前夫哥": {
            "name": "lucky",
            "age": 23,
            "height": 193,  # 从网页上拿到的数据. 可能有, 可能没有
            "hobby": ["摩托车", "上班"]
        }
    },

    "children": [
        {"name": "alex1", "age": 41},
        {"name": "alex2", "age": 42},
        {"name": "alex3", "age": 43},
        {"name": "alex4", "age": 44},
        {"name": "alex5", "age": 45},
    ]
}

# # 上述字典就是一个字典的嵌套. 如何从嵌套的内容中获取到你需要的那个..
# # 剥洋葱: 一层一层的获取...
# print(person['age'])
# # 汪峰老婆的年龄
# print(person['wife']['age'])
# # 拿到前夫哥的年龄
# print(person['wife']['前夫哥']['age'])
# # 获取汪峰老婆的爱好
# print(person['wife']['hobby'])
# # 我想来一波汪峰老婆的每一个爱好.
# for item in person['wife']['hobby']:
#     print(item)

# # 打印汪峰每个孩子的名字和年龄(必会的)
# for item in person['children']:
#     print(item['name'], item['age'])
#
#
# r = person.get("wife")["前夫哥"].get("height")
# if r:
#     pass


# # {code: 0, msg: success, data:[{}, {}]}
# # {code: 9999, msg: error, data:None}  错了
# # 被服务器反爬..
# # 有可能会返回给你各种五花八门的状况. html, {code: 9999, msg: error, data:None}
#
dic = {
    "current": 2,
    "limit": 20,
    "count": 408995,
    "list": [{"id":1381849,"prodName":"绿豆芽","prodCatid":1186,"prodCat":"蔬菜","prodPcatid":None,"prodPcat":"","lowPrice":"0.95","highPrice":"1.0","avgPrice":"0.98","place":"","specInfo":"","unitInfo":"斤","pubDate":"2022-12-30 00:00:00","status":None,"userIdCreate":138,"userIdModified":None,"userCreate":"admin","userModified":None,"gmtCreate":None,"gmtModified":None},{"id":1381848,"prodName":"黄豆芽","prodCatid":1186,"prodCat":"蔬菜","prodPcatid":None,"prodPcat":"","lowPrice":"0.85","highPrice":"0.9","avgPrice":"0.88","place":"","specInfo":"","unitInfo":"斤","pubDate":"2022-12-30 00:00:00","status":None,"userIdCreate":138,"userIdModified":None,"userCreate":"admin","userModified":None,"gmtCreate":None,"gmtModified":None},{"id":1381847,"prodName":"番茄","prodCatid":1186,"prodCat":"蔬菜","prodPcatid":None,"prodPcat":"","lowPrice":"1.0","highPrice":"1.4","avgPrice":"1.2","place":"蒙冀鲁川","specInfo":"黑框","unitInfo":"斤","pubDate":"2022-12-30 00:00:00","status":None,"userIdCreate":138,"userIdModified":None,"userCreate":"admin","userModified":None,"gmtCreate":None,"gmtModified":None},{"id":1381846,"prodName":"番茄","prodCatid":1186,"prodCat":"蔬菜","prodPcatid":None,"prodPcat":"","lowPrice":"1.2","highPrice":"1.8","avgPrice":"1.5","place":"冀蒙","specInfo":"纸箱\\泡沫箱","unitInfo":"斤","pubDate":"2022-12-30 00:00:00","status":None,"userIdCreate":138,"userIdModified":None,"userCreate":"admin","userModified":None,"gmtCreate":None,"gmtModified":None},{"id":1381845,"prodName":"番茄","prodCatid":1186,"prodCat":"蔬菜","prodPcatid":None,"prodPcat":"","lowPrice":"2.0","highPrice":"2.5","avgPrice":"2.25","place":"鲁","specInfo":"白框","unitInfo":"斤","pubDate":"2022-12-30 00:00:00","status":None,"userIdCreate":138,"userIdModified":None,"userCreate":"admin","userModified":None,"gmtCreate":None,"gmtModified":None},{"id":1381844,"prodName":"黄瓜","prodCatid":1186,"prodCat":"蔬菜","prodPcatid":None,"prodPcat":"","lowPrice":"2.7","highPrice":"3.0","avgPrice":"2.85","place":"鲁辽云","specInfo":"袋\\箱","unitInfo":"斤","pubDate":"2022-12-30 00:00:00","status":None,"userIdCreate":138,"userIdModified":None,"userCreate":"admin","userModified":None,"gmtCreate":None,"gmtModified":None},{"id":1381843,"prodName":"黄瓜","prodCatid":1186,"prodCat":"蔬菜","prodPcatid":None,"prodPcat":"","lowPrice":"3.5","highPrice":"4.0","avgPrice":"3.75","place":"冀","specInfo":"鲜干花","unitInfo":"斤","pubDate":"2022-12-30 00:00:00","status":None,"userIdCreate":138,"userIdModified":None,"userCreate":"admin","userModified":None,"gmtCreate":None,"gmtModified":None},{"id":1381842,"prodName":"小黄瓜","prodCatid":1186,"prodCat":"蔬菜","prodPcatid":None,"prodPcat":"","lowPrice":"4.5","highPrice":"5.5","avgPrice":"5.0","place":"辽鲁","specInfo":"旱\\荷兰","unitInfo":"斤","pubDate":"2022-12-30 00:00:00","status":None,"userIdCreate":138,"userIdModified":None,"userCreate":"admin","userModified":None,"gmtCreate":None,"gmtModified":None},{"id":1381841,"prodName":"茄子","prodCatid":1186,"prodCat":"蔬菜","prodPcatid":None,"prodPcat":"","lowPrice":"0.6","highPrice":"2.7","avgPrice":"1.65","place":"冀鲁蒙云","specInfo":"","unitInfo":"斤","pubDate":"2022-12-30 00:00:00","status":None,"userIdCreate":138,"userIdModified":None,"userCreate":"admin","userModified":None,"gmtCreate":None,"gmtModified":None},{"id":1381840,"prodName":"长茄","prodCatid":1186,"prodCat":"蔬菜","prodPcatid":None,"prodPcat":"","lowPrice":"1.0","highPrice":"2.0","avgPrice":"1.5","place":"冀辽","specInfo":"","unitInfo":"斤","pubDate":"2022-12-30 00:00:00","status":None,"userIdCreate":138,"userIdModified":None,"userCreate":"admin","userModified":None,"gmtCreate":None,"gmtModified":None},{"id":1381839,"prodName":"线茄","prodCatid":1186,"prodCat":"蔬菜","prodPcatid":None,"prodPcat":"","lowPrice":"1.5","highPrice":"5.5","avgPrice":"3.5","place":"冀京闽","specInfo":"袋\\箱","unitInfo":"斤","pubDate":"2022-12-30 00:00:00","status":None,"userIdCreate":138,"userIdModified":None,"userCreate":"admin","userModified":None,"gmtCreate":None,"gmtModified":None},{"id":1381838,"prodName":"广茄","prodCatid":1186,"prodCat":"蔬菜","prodPcatid":None,"prodPcat":"","lowPrice":"2.5","highPrice":"3.5","avgPrice":"3.0","place":"云京","specInfo":"","unitInfo":"斤","pubDate":"2022-12-30 00:00:00","status":None,"userIdCreate":138,"userIdModified":None,"userCreate":"admin","userModified":None,"gmtCreate":None,"gmtModified":None},{"id":1381837,"prodName":"冬瓜","prodCatid":1186,"prodCat":"蔬菜","prodPcatid":None,"prodPcat":"","lowPrice":"0.6","highPrice":"0.8","avgPrice":"0.7","place":"豫桂","specInfo":"吊","unitInfo":"斤","pubDate":"2022-12-30 00:00:00","status":None,"userIdCreate":138,"userIdModified":None,"userCreate":"admin","userModified":None,"gmtCreate":None,"gmtModified":None},{"id":1381836,"prodName":"冬瓜","prodCatid":1186,"prodCat":"蔬菜","prodPcatid":None,"prodPcat":"","lowPrice":"0.3","highPrice":"0.4","avgPrice":"0.35","place":"苏","specInfo":"地","unitInfo":"斤","pubDate":"2022-12-30 00:00:00","status":None,"userIdCreate":138,"userIdModified":None,"userCreate":"admin","userModified":None,"gmtCreate":None,"gmtModified":None},{"id":1381835,"prodName":"毛冬瓜","prodCatid":1186,"prodCat":"蔬菜","prodPcatid":None,"prodPcat":"","lowPrice":"0.7","highPrice":"0.8","avgPrice":"0.75","place":"豫","specInfo":"长\\小","unitInfo":"斤","pubDate":"2022-12-30 00:00:00","status":None,"userIdCreate":138,"userIdModified":None,"userCreate":"admin","userModified":None,"gmtCreate":None,"gmtModified":None},{"id":1381834,"prodName":"架豆","prodCatid":1186,"prodCat":"蔬菜","prodPcatid":None,"prodPcat":"","lowPrice":"6.0","highPrice":"9.5","avgPrice":"7.75","place":"冀云闽","specInfo":"","unitInfo":"斤","pubDate":"2022-12-30 00:00:00","status":None,"userIdCreate":138,"userIdModified":None,"userCreate":"admin","userModified":None,"gmtCreate":None,"gmtModified":None},{"id":1381833,"prodName":"豆王","prodCatid":1186,"prodCat":"蔬菜","prodPcatid":None,"prodPcat":"","lowPrice":"5.0","highPrice":"6.5","avgPrice":"5.75","place":"辽云闽","specInfo":"","unitInfo":"斤","pubDate":"2022-12-30 00:00:00","status":None,"userIdCreate":138,"userIdModified":None,"userCreate":"admin","userModified":None,"gmtCreate":None,"gmtModified":None},{"id":1381832,"prodName":"扁豆","prodCatid":1186,"prodCat":"蔬菜","prodPcatid":None,"prodPcat":"","lowPrice":"5.0","highPrice":"6.8","avgPrice":"5.9","place":"冀鲁","specInfo":"","unitInfo":"斤","pubDate":"2022-12-30 00:00:00","status":None,"userIdCreate":138,"userIdModified":None,"userCreate":"admin","userModified":None,"gmtCreate":None,"gmtModified":None},{"id":1381831,"prodName":"豇豆","prodCatid":1186,"prodCat":"蔬菜","prodPcatid":None,"prodPcat":"","lowPrice":"3.5","highPrice":"6.0","avgPrice":"4.75","place":"云闽桂海","specInfo":"湿\\干","unitInfo":"斤","pubDate":"2022-12-30 00:00:00","status":None,"userIdCreate":138,"userIdModified":None,"userCreate":"admin","userModified":None,"gmtCreate":None,"gmtModified":None},{"id":1381830,"prodName":"白不老","prodCatid":1186,"prodCat":"蔬菜","prodPcatid":None,"prodPcat":"","lowPrice":"4.8","highPrice":"6.8","avgPrice":"5.8","place":"辽鲁闽","specInfo":"","unitInfo":"斤","pubDate":"2022-12-30 00:00:00","status":None,"userIdCreate":138,"userIdModified":None,"userCreate":"admin","userModified":None,"gmtCreate":None,"gmtModified":None}]}

#
# for item in dic['list']:  # item 拿到的就是列表中的每一个小字典.
#     print(item['prodName'], item['highPrice'])

# 21:35 继续

