import asyncio
from kitchenkit import *
from kitchenkit.prep import async_cook, async_microwave

async def launch_prep():
    put_on_apron()
    meatloaf_coro = async_microwave(Meatloaf())
    pasta_coro = async_cook(Pasta())
    food = await asyncio.gather(
        meatloaf_coro,
        pasta_coro,
        
    )
    serve_food(*food)

if __name__ == "__main__":
    asyncio.run(launch_prep())
