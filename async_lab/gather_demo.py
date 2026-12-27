import asyncio

async def slow1():
    await asyncio.sleep(1)
    print("slow1 done")
    return "result from slow1"

async def slow2():
    await asyncio.sleep(2)
    print("slow2 done")
    return "result from slow2"

async def main():
    start = asyncio.get_event_loop().time()
    # results = await asyncio.gather(slow1(), slow2())
    #start1 = await slow1()     #added sequential awaits for testing
    #start2 = await slow2()     #added sequential awaits for testing
    task1 = asyncio.create_task(slow1())
    task2 = asyncio.create_task(slow2())

    results = await asyncio.gather (task1, task2) 

    end = asyncio.get_event_loop().time()
    print("results:", results)
    print("tasks total:", end - start)

if __name__ == "__main__":
    asyncio.run(main())


