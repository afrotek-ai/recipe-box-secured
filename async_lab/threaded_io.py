import threading
import time
import httpx

BASE_URL = "http://127.0.0.1:5001/nutrition"

BATCHES = [
    ("eggs", 1),
    ("milk", 3),
    ("bread", 5),
]

def fetch_ingredient(ingredient: str):
    url = f"{BASE_URL}/{ingredient}"
    response = httpx.get(url)
    response.raise_for_status()

def count_slowly(n: int) -> int:
    total = 0
    for i in range(n):
        total += i
    return total

def main():
    n = 20_000_000

    def worker():
        count_slowly(n)

    threads = []
    start = time.perf_counter()
    for _ in range(2):
        t = threading.Thread(target=worker)
        t.start()
        threads.append(t)
    for t in threads:
        t.join()

    end = time.perf_counter()
    print(f"Threaded CPU: {end - start:.2f} seconds")



'''
def main():
    n = 20_000_000

    start = time.perf_counter()
    count_slowly(n)
    count_slowly(n)
    end = time.perf_counter()

    print(f"Sequential CPU: {end - start:.2f} seconds")
'''

'''
def main():
    start = time.perf_counter()

    ingredient = "milk"
    count = 3

    threads = []
    for _ in range(count):
        thread = threading.Thread(target=fetch_ingredient, args=(ingredient,))
        thread.start()
        threads.append(thread)

    for thread in threads:
        thread.join()

    end = time.perf_counter()
    print(f"Elapsed: {end - start:.2f} seconds")
'''
'''
def main():
    start = time.perf_counter()

    for ingredient, count in BATCHES:
        url = f"{BASE_URL}/{ingredient}"
        for _ in range(count):
            response = httpx.get(url)
            response.raise_for_status()

    end = time.perf_counter()
    print(f"Elapsed: {end - start:.2f} seconds")
'''

if __name__ == "__main__":
    main()
