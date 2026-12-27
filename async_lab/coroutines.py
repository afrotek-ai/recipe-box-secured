import asyncio
import time

async def fetch_stuff():
    print("starting fetch_stuff")
    #await asyncio.sleep(1)
    time.sleep(1)
    print("finishing fetch_stuff")
    return "done"

async def main():
    start = time.perf_counter()
    result = await fetch_stuff()
    end = time.perf_counter()
    print("after await, result is:", result)
    print(f"blocked CPU: {end - start:.2f} seconds")

asyncio.run(main())



