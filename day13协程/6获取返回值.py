import asyncio


async def run():
    print('lucky is a good man')
    return '返回值'


# 回调函数  用于获取返回值
def call_back(f):
    print(f.result(), '===========')

if __name__ == '__main__':
    cor = run()  # 创建协会曾对象
    # 封装任务
    task = asyncio.ensure_future(cor)
    # 获取返回值
    task.add_done_callback(call_back)
    # 获取事件循环
    loop = asyncio.get_event_loop()
    # 注册到事件循环上
    loop.run_until_complete(task)

