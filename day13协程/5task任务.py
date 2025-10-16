import asyncio

async def run():
    print('lucky is a good man')



if __name__ == '__main__':
    cor = run()
    # 创建任务
    task = asyncio.ensure_future(cor)
    # print(task)
    loop = asyncio.get_event_loop()
    # 把任务注册到事件循环上
    loop.run_until_complete(task)