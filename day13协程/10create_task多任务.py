import asyncio

async def run(i):
    print('开启任务=====', i)
    await asyncio.sleep(2)
    print('结束任务=====', i)


if __name__ == '__main__':
    task_list = []  # 存储任务的列表
    loop = asyncio.get_event_loop()
    for i in range(1, 5):
        cor = run(i)
        task = loop.create_task(cor)
        task_list.append(task)
    loop.run_until_complete(asyncio.wait(task_list))