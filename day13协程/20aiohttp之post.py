import aiohttp
import asyncio

async def main():
    async with aiohttp.ClientSession() as session:
        async with session.post('http://httpbin.org/post', data='传递数据') as res:
            print(res.status)
            print(await res.json())
            # print(await res.text(encoding='GBK/UTF-8'))
            print(await res.text())
            print(await res.read())


if __name__ == '__main__':
    asyncio.run(main())