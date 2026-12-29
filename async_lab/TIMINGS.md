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


For timeouts.py
The timeout values tried (2.0 / 2.0 / 0.5). 
response1 succeeded, returned JSON
response1 succeeded, returned JSON
response3 failed, returned TIMED OUT

Trade-off: a shorter timeout makes your app more responsive, but you risk throwing away results that would have arrived a bit later. A longer timeout gives you more complete data, but users wait longer.
With all three at 0.5s for a ~1s service, all would time out and your script would clearly say so, instead of hanging.


