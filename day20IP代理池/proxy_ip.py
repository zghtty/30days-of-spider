'''
当前为关于ip 的获取删除 增加/减少权重等操作
'''
import redis
from settings import *  # 导入配置
import random

class ProxyIP:
    def __init__(self):
        # 连接数据库
        self.r = redis.Redis(host=HOST, port=PORT, password=PASSWORD, db=DB, decode_responses=True)

    # ip添加到ip代理池
    def zset_zadd(self, ip):
        self.r.zadd(ZSET_NAME, {ip:SCORE})


    # 更改权重
    def zset_zincrby(self, ip):
        # 查看一下当前权重是多少?
        score = self.r.zscore(ZSET_NAME, ip)
        if score > MIN_SCORE:
            # 当前权重 -1
            self.r.zincrby(ZSET_NAME, -1, ip)
        else:
            # 直接删除ip
            print(ip, '不可用 已被删除~')
            self.r.zrem(ZSET_NAME, ip)

    # 获取所有ip
    def get_all_ip(self):
        return self.r.zrange(ZSET_NAME, 0, -1)


    # 获取可用ip
    def get_ip(self):
        # 获取权重最高的IP
        ip = self.r.zrangebyscore(ZSET_NAME, SCORE, SCORE, 0, -1)
        if ip:
            # 返回一个随机ip
            return random.choice(ip)
        # 下一轮的筛选
        ip = self.r.zrangebyscore(ZSET_NAME, MIN_SCORE, SCORE, 0, -1)
        if ip:
            # 返回一个随机ip
            return random.choice(ip)
        print('无能为力~ 没有可用ip')






