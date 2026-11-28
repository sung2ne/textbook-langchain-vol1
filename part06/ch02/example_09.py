import asyncio
import aiohttp

async def fetch(session, url):
    async with session.get(url) as response:
        return await response.json()

async def fetch_multiple(urls):
    async with aiohttp.ClientSession() as session:
        tasks = [fetch(session, url) for url in urls]
        return await asyncio.gather(*tasks)


# 사용
urls = [
    "https://open.er-api.com/v6/latest/USD",
    "https://nagerholidays.com/api/v4/Holidays/KR/2026",
]

results = asyncio.run(fetch_multiple(urls))
