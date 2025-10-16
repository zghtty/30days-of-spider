import asyncio


async def run(i):
    print('开始执行=======lucky is a good man', i)
    await asyncio.sleep(2)
    print('结束执行=======lucky is a good man', i)


if __name__ == '__main__':
    task_list = []  # 存储我们多个任务的列表
    for i in range(1, 5):
        cor = run(i)
        # 创建任务
        task = asyncio.ensure_future(cor)
        task_list.append(task)

    loop = asyncio.get_event_loop()
    loop.run_until_complete(asyncio.wait(task_list))