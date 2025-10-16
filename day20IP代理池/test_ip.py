'''
当前为测色ip是否可用
'''
from proxy_ip import ProxyIP
import aiohttp
import asyncio



async def test_ip(ip, redis, sem):
    try:
        # 使用信号量
        async with sem:
            async with aiohttp.ClientSession() as sessoin:
                async with sessoin.get('http://httpbin.org/ip', proxy='http://'+ip, timeout=20) as resp:
                    con = await resp.read()
                    if con:
                        # 请求成功  权重设为最大
                        redis.zset_zadd(ip)
                    else:
                        # 降低权重
                        redis.zset_zincrby(ip)
                        print(ip, '降低权重')
    except:
        # 降低权重
        redis.zset_zincrby(ip)
        print(ip, '降低权重')


async def main():
    # 实例化操作ip类
    redis = ProxyIP()
    # 获取全部ip
    ip_list = redis.get_all_ip()
    # 创建信号量 限制并发
    sem = asyncio.Semaphore(100)
    task = []
    if ip_list:
        for ip in ip_list:
            task.append(asyncio.create_task(test_ip(ip, redis, sem)))

        await asyncio.wait(task)


def run():
    while True:
        try:
            asyncio.run(main())
        except:
            pass


if __name__ == '__main__':
    run()
