import asyncio
import kitchenkit as kk
from kitchenkit.prep import async_microwave, async_cook


async def prep_lunch():
    kk.put_on_apron()
    turkey = async_microwave(kk.Turkey())
    rice = async_cook(kk.Rice())
    couscous = async_cook(kk.Couscous())
    food = await asyncio.gather(
        asyncio.to_thread(kk.peel_and_slice, kk.Onion()), turkey, rice, couscous
    )
    kk.serve_food(*food)


if __name__ == "__main__":
    asyncio.run(prep_lunch())
