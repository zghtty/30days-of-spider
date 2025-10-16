import aiohttp
import asyncio

async def main():
    async with aiohttp.ClientSession() as session:
        async with session.get('http://httpbin.org/get', params={'name': 'lucky', 'age': 18}) as res:
            # print(res.status)
            print(await res.json())
            # print(await res.text(encoding='GBK/UTF-8'))
            # print(await res.text())
            # print(await res.read())
            print(res.url)

if __name__ == '__main__':
    asyncio.run(main())