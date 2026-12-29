import httpx
import asyncio

async def fetch_with_timeout(client, url, timeout_seconds):
    try:    # bounded wait
        return await asyncio.wait_for(
            client.get(url),
            timeout=timeout_seconds,
        )
    except asyncio.TimeoutError:
        return {
            "status": "timeout",
            "url": url,
            "timeout_seconds": timeout_seconds,
        }

async def main():
    start = asyncio.get_event_loop().time()

    async with httpx.AsyncClient() as client:
        # three requests with their own timeouts
        coro1 = fetch_with_timeout(
            client, "http://localhost:5001/nutrition/milk", 2.0
        )
        coro2 = fetch_with_timeout(
            client, "http://localhost:5001/nutrition/milk", 2.0
        )
        coro3 = fetch_with_timeout(
            client, "http://localhost:5001/nutrition/milk", 0.5
        )

        response1, response2, response3 = await asyncio.gather(
            coro1, coro2, coro3
        )

    end = asyncio.get_event_loop().time()

    for idx, r in enumerate([response1, response2, response3], start=1):
        if isinstance(r,dict) and r.get("status") == "timeout":
            seconds = r["timeout_seconds"]
            url = r["url"]
            print(f"response{idx}: TIMED OUT after {seconds}s for URL {url}")
        else:
            print(f"response{idx}:", r.text)

    print("concurrent total:", end - start)

if __name__ == "__main__":
    asyncio.run(main())

