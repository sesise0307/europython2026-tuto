import asyncio
import kitchenkit as kk
from kitchenkit.prep import async_microwave, async_cook


async def prep_launch():
    kk.put_on_apron()
    meatloaf_coro = async_microwave(kk.RoastedChicken())
    pasta_coro = async_cook(kk.Rice())
    food = await asyncio.gather(
        asyncio.to_thread(kk.peel_and_slice, kk.Tomato()),
        asyncio.to_thread(kk.peel_and_slice, kk.Onion()),
        meatloaf_coro,
        pasta_coro,
    )
    kk.serve_food(*food)


if __name__ == "__main__":
    asyncio.run(prep_launch())
