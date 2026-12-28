Synchronous baseline (slow-service on localhost:5001)
1 call to eggs: 1.07 s
3 calls to milk: 3.08 s
5 calls to bread: 5.14 s
Date: 2026-12-25
Notes: All calls made sequentially using httpx from sync_baseline.py.


Asynchronous concurrent baseline (slow-service on localhost:5001)

3 concurrent calls to milk: 1.37 s

Date: 2026-12-27

Notes: Used httpx.AsyncClient with asyncio.gather for three /nutrition/milk requests.
