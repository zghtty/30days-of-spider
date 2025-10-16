import asyncio

async def run():
    print('lucky is a good man')



if __name__ == '__main__':
    cor = run()
    # 获取事件循环
    loop = asyncio.get_event_loop()
    # 携程对象注册到事件循环上
    loop.run_until_complete(cor)