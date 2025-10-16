# IP代理池

## 一 功能划分

+ get_ip.py    抓取免费ip
+ test_ip.py   测试ip是否可用
+ proxy_ip.py   处理当前ip可用或者不可用的操作以及添加到redis 的操作
+ app.py   获取可用ip的接口
+ settings.py   整个ip代理池里面的配置
+ main.py   启动程序





## 二 redis命令

+ zadd  添加
+ zscore  获取成员的权重
+ zincrby   增加/减少权重
+ zrem  删除
+ zrangebyscore 获取范围区间的权重
+ zrange  获取范围区间的ip

