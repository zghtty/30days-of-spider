import aiofiles
import asyncio



async def main():

    async with aiofiles.open('xxxx.txt', 'w', encoding='UTF-8') as f:
        await f.write('lucky is a good man')


asyncio.run(main())