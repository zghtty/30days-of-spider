'''
整个当前项目的配置文件
'''
HOST = '127.0.0.1'
PORT = 6379
PASSWORD = '123456'
DB = 0
ZSET_NAME = 'proxy_redis'
SCORE = 100  # 默认最高权重为100
MIN_SCORE = 80  # 最低权重值
