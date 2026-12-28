# Execution Model Decision Rule (updated 2026-12-27)

## Synchronous
- Use plain synchronous code when the script is small or simple and waiting time is minimal.
- Good default when you don’t need lots of overlapping I/O and clarity matters most.

## Threads
- Use threads when you have many **I/O-bound** calls (HTTP, file, DB, etc.) and you want to **overlap the waiting**.
- In my measurements:
  - 3 synchronous HTTP calls took about 3.12 seconds.
  - The same 3 calls using threads took about 1.08 seconds.
- Explanation: each call still takes about 1 second, but threads let the waits happen at the same time.

## Async
- Async is also for **I/O-bound** situations with lots of concurrent waits.
- It can scale to many more simultaneous operations than threads in some cases, but is more complex to write and reason about.
- This section is **DRAFT** and based on theory; I will refine it after doing actual async measurements.

## CPU-bound and processes
- For truly heavy **CPU-bound** tasks (lots of pure Python computation and little I/O), threads **did not** help in my tests.
  - Sequential: two runs of a counting loop took about 1.31 seconds.
  - Threaded: two threads doing the same work took about 1.28 seconds (no real speedup).
- Under CPython’s global interpreter lock (GIL), only one thread at a time can run Python bytecode, so CPU-bound threads mostly just take turns.
- For serious CPU-bound parallelism, **processes** are usually the right direction, but implementing them is out of scope for this lesson.

## async HTTP client with httpx.AsyncClient 
If I have multiple independent HTTP calls to a slow service
(e.g., three /nutrition/milk requests that each take about 1 second),
I should consider using async with httpx.AsyncClient and asyncio.gather.

Reason:
Async lets me start all the HTTP calls at once and overlap the network waits.
In my measurements:
- 3 synchronous /milk calls took about 3.08 s
- 3 async sequential /milk calls took about 3.89 s
- 3 async concurrent /milk calls with gather took about 1.37 s

Async did NOT make each call faster; it reduced the total client wait time
by overlapping the waiting periods for independent requests.
