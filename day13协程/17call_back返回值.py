import asyncio

async def run(i):
    print('开启任务=====', i)
    await asyncio.sleep(2)
    print('结束任务=====', i)
    return i


def call_back(f):
    print('返回=====', f.result())


async def main():
    task_list = []  # 存储任务的列表
    for i in range(1, 5):
        cor = run(i)
        task = asyncio.create_task(cor)
        # 添加回调
        task.add_done_callback(call_back)
        task_list.append(task)
    return await asyncio.gather(*task_list)


if __name__ == '__main__':
    loop = asyncio.get_event_loop()
    done = loop.run_until_complete(main())
    print(done)
    for d in done:
        print(d)


import asyncio

async def run(i):
    print('开启任务=====', i)
    await asyncio.sleep(2)
    print('结束任务=====', i)
    return i

def call_back(f):
    print('返回=====', f.result())

async def main():
    task_list = []
    for i in range(1, 5):
        task = asyncio.create_task(run(i))
        task.add_done_callback(call_back)  # 绑定回调
        task_list.append(task)
    return await asyncio.gather(*task_list)

if __name__ == '__main__':
    done = asyncio.run(main())  # 自动管理事件循环
    print(done)
    for d in done:
        print(d)