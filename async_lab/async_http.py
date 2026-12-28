import httpx
import asyncio


async def main():
    start = asyncio.get_event_loop().time()
    async with httpx.AsyncClient() as client:

        coro1 = client.get("http://localhost:5001/nutrition/milk")
        coro2 = client.get("http://localhost:5001/nutrition/milk")
        coro3 = client.get("http://localhost:5001/nutrition/milk")

        response1, response2, response3 = await asyncio.gather(coro1, coro2, coro3)

        end = asyncio.get_event_loop().time()
        print(response1.text)
        print(response2.text)
        print(response3.text)
    
        print("concurrent total:", end - start)

if __name__ == "__main__":
    asyncio.run(main())



