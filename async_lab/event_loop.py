# Blocking-call rule:
# If a coroutine is using a blocking call (time.sleep), then the event loop can't run other coroutines.

import asyncio
import time
''' Sequential main()
async def worker_a():
    print("starting worker A")
    #await asyncio.sleep(1)
    time.sleep(1)       # <-- blocking
    print("finishing worker A")
    return "done"

async def worker_b():
    print("starting worker B")
    await asyncio.sleep(1)
    print("finishing worker B")
    return "done"

async def main():
    start = time.perf_counter()
    result_a = await worker_a()
    result_b = await worker_b()
    end = time.perf_counter()
    print("after await, result is:", (result_a, result_b))
    print(f"blocked CPU: {end - start:.2f} seconds")

asyncio.run(main())
'''

async def worker(name, delay):
    print(f"{name} start")
    await asyncio.sleep(delay)
    #time.sleep(delay)               # blocking / remove to go back to interleaved
    #total = sum(range(1000))    #just a quick calculation
    print(f"{name} after first sleep")
    await asyncio.sleep(delay)
    print(f"{name} done")
    

async def healthy_main():  # interleaved main() 
    start = time.perf_counter()

    # run A and B together
    await asyncio.gather(
        worker("A", 1),
        worker("B", 1),
    )

    end = time.perf_counter()
    print(f"healthy took: {end - start:.2f} seconds")


if __name__ == "__main__":
    asyncio.run(healthy_main())



