"""
DAY 29: Concurrency & Parallelism - threading, ProcessPoolExecutor & asyncio
"""

import asyncio
import threading
import time
from concurrent.futures import ThreadPoolExecutor

# ==============================================================================
# PART 1: SIR LE SIKAYEKO (INSTRUCTOR DEMO - 1.5 HR LECTURE)
# ==============================================================================
shared_counter = 0
lock = threading.Lock()

def increment_worker(times: int):
    global shared_counter
    for _ in range(times):
        with lock:
            shared_counter += 1

threads = [threading.Thread(target=increment_worker, args=(1000,)) for _ in range(4)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print("Thread-Safe Counter (Expected 4000):", shared_counter)


# ==============================================================================
# PART 2: CLASSWORK / PRACTICE (STUDENT LAB - HANDS-ON PROOF)
# ==============================================================================
# Practice 1: Concurrent I/O Downloads using ThreadPoolExecutor
print("\n--- PRACTICE 1: THREADPOOL EXECUTOR ---")
def download_chunk(chunk_id: int) -> str:
    time.sleep(0.15)
    return f"Chunk-{chunk_id} downloaded"

t0 = time.perf_counter()
with ThreadPoolExecutor(max_workers=4) as executor:
    chunk_results = list(executor.map(download_chunk, [1, 2, 3, 4]))
print("Results:", chunk_results)
print(f"Elapsed with 4 threads: {time.perf_counter() - t0:.2f}s (vs ~0.60s sequential)")

# Practice 2: Asyncio Concurrent Microservice Aggregator
print("\n--- PRACTICE 2: ASYNCIO CONCURRENT FETCH ---")
async def fetch_endpoint(name: str, latency: float) -> dict:
    await asyncio.sleep(latency)
    return {"service": name, "latency_s": latency, "status": "OK"}

async def run_aggregator():
    start = time.perf_counter()
    results = await asyncio.gather(
        fetch_endpoint("UserService", 0.25),
        fetch_endpoint("WalletService", 0.20),
        fetch_endpoint("TripService", 0.30),
        fetch_endpoint("NotificationService", 0.15),
    )
    total = time.perf_counter() - start
    for res in results:
        print(" ", res)
    print(f"All 4 async services completed in {total:.2f}s (vs 0.90s sequential)!")

if __name__ == "__main__":
    asyncio.run(run_aggregator())
