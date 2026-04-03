import asyncio
import time

# --- 1. CORE CONCEPTS ---
async def simple_task(n, delay=1):
    """A basic coroutine: 'async def' marks it as a task that can be paused."""
    print(f"Task {n} starting (delay {delay}s)")
    await asyncio.sleep(delay)  # 'await' yields control back to the event loop
    print(f"Task {n} finished")
    return n * 10

# --- 2. RUNNING CONCURRENTLY ---
async def concurrency_demo():
    # gather: Runs all tasks and waits for all to finish
    print("\n[Gathering tasks...]")
    results = await asyncio.gather(simple_task(1), simple_task(2))
    print(f"Results: {results}")

    # create_task: Schedules a task to run immediately in the background
    print("\n[Creating background task...]")
    bg_task = asyncio.create_task(simple_task(3, delay=2))
    print("Main loop is free to do other things while Task 3 runs...")
    await bg_task # Wait for it eventually

# --- 3. TIMEOUTS & LIMITS ---
async def limits_demo():
    try:
        # wait_for: Forces a task to finish within a deadline
        print("\n[Running with timeout...]")
        await asyncio.wait_for(simple_task(4, delay=5), timeout=1)
    except asyncio.TimeoutError:
        print("Task 4 timed out and was cancelled!")

# --- 4. STREAMING RESULTS ---
async def as_completed_demo():
    # as_completed: Returns results as soon as each task finishes
    print("\n[Iterating as tasks complete...]")
    tasks = [simple_task(i, delay=d) for i, d in zip([5, 6], [2, 1])]
    for coro in asyncio.as_completed(tasks):
        result = await coro
        print(f"One task returned: {result}")

# --- 5. HANDLING BLOCKING (SYNC) CODE ---
def sync_blocking_io():
    """Simulates a library that doesn't support async (like 'requests' or 'time.sleep')"""
    time.sleep(1) 
    return "Sync Work Done"

async def bridge_demo():
    # to_thread: Runs blocking code in a separate thread so the loop doesn't freeze
    print("\n[Bridging sync code...]")
    result = await asyncio.to_thread(sync_blocking_io)
    print(result)

# --- 6. SYNCHRONIZATION ---
async def queue_demo():
    # Queue: Perfect for Producer/Consumer patterns
    q = asyncio.Queue()
    
    async def producer():
        for i in range(3):
            await q.put(f"Packet {i}")
            await asyncio.sleep(0.1)
            
    async def consumer():
        while True:
            item = await q.get()
            print(f"Consumed {item}")
            q.task_done()

    p = asyncio.create_task(producer())
    c = asyncio.create_task(consumer())
    await p
    await q.join() # Wait for all items to be processed
    c.cancel() # Stop the infinite consumer

# --- ENTRY POINT ---
async def main():
    await concurrency_demo()
    await limits_demo()
    await as_completed_demo()
    await bridge_demo()
    await queue_demo()

if __name__ == "__main__":
    # run: Starts the event loop and manages the final cleanup
    asyncio.run(main())