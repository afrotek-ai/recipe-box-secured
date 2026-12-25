import time
import httpx

BASE_URL = "http://127.0.0.1:5001/nutrition"


def time_calls(ingredient: str, count: int) -> None:
  """Make `count` sequential GET requests and print the total elapsed time."""
  url = f"{BASE_URL}/{ingredient}"
  start = time.perf_counter()

  for _ in range(count):
    response = httpx.get(url)
    response.raise_for_status()

  elapsed = time.perf_counter() - start
  print(f"{count} call(s) for '{ingredient}': {elapsed:.2f} seconds")


# 1 call for eggs
time_calls("eggs", 1)

# 3 calls in a row for milk
time_calls("milk", 3)

# 5 calls in a row for bread
time_calls("bread", 5)


# Bellow is if you wanted the function to return a value to be printed with each call instead of returning none
'''
def time_calls(ingredient: str, count: int) -> float:
  """Make `count` sequential GET requests and return the total elapsed time."""
  url = f"{BASE_URL}/{ingredient}"
  start = time.perf_counter()

  for _ in range(count):
    response = httpx.get(url)
    response.raise_for_status()

  return time.perf_counter() - start


# 1 call for eggs
eggs_time = time_calls("eggs", 1)
print(f"1 call(s) for 'eggs': {eggs_time:.2f} seconds")

# 3 calls in a row for milk
milk_time = time_calls("milk", 3)
print(f"3 call(s) for 'milk': {milk_time:.2f} seconds")

# 5 calls in a row for bread
bread_time = time_calls("bread", 5)
print(f"5 call(s) for 'bread': {bread_time:.2f} seconds")
'''

