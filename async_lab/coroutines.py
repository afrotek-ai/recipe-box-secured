import asyncio

async def fetch_stuff():
    print("starting fetch_stuff")
    await asyncio.sleep(1)
    print("finishing fetch_stuff")
    return "done"

async def main():
    result = await fetch_stuff()
    print("after await, result is:", result)

asyncio.run(main())



