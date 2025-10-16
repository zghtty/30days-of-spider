import asyncio

async def run():
    print('lucky is a good man')



if __name__ == '__main__':
    cor = run()
    # print(cor)
    # python3.7 及以上才有
    asyncio.run(cor)