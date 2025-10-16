import asyncio

async def run(i):
    print('开启任务=====', i)
    await asyncio.sleep(2)
    print('结束任务=====', i)
    return i


async def main():
    task_list = []  # 存储任务的列表
    for i in range(1, 5):
        cor = run(i)
        task = asyncio.create_task(cor)
        task_list.append(task)
    return await asyncio.wait(task_list)


if __name__ == '__main__':
    loop = asyncio.get_event_loop()
    done, spending = loop.run_until_complete(main())
    for d in done:
        print(d.result())