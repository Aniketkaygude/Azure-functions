import asyncio
import time

async def task(name):
    print(f"Task {name} started...")
    await asyncio.sleep(3) # Non-blocking pause
    print(f"Task {name} finished!")


async def task2(name):
    print(f"Task {name} started...")
    await asyncio.sleep(3) # Non-blocking pause
    print(f"Task {name} finished!")

async def main():
    start_time = time.perf_counter()
    
    # 1. Schedule Task A in the background
    t1 = asyncio.create_task(task("ds"))

    print("Ds;dsld (This prints immediately!)")

    # 2. Schedule Task B in the background
    t2 = asyncio.create_task(task2("dad"))
 
    # 3. Now wait for them to finish
    await t1
    await t2

    end_time = time.perf_counter()
    print(f"\nTotal time taken: {end_time - start_time:.2f} seconds") # Now 3 seconds!

    start_time = time.perf_counter()
    
    print("--- Starting Async Tasks ---")
    # gather() runs them all at once
    # await asyncio.gather(
    #     task("A"),
    #     task("B"),
    #     task("C")
    # )

    await task("ds")

    print("Ds;dsld")
    await task2("dad")
 
    end_time = time.perf_counter()
    print(f"\nTotal time taken: {end_time - start_time:.2f} seconds")

asyncio.run(main())



