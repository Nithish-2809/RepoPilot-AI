
import asyncio
from batch_analyzer import analyze_batch


async def analyze_batches(batches):

    semaphore = asyncio.Semaphore(3)

    async def process(batch):
        async with semaphore:
            return await analyze_batch(batch)

    tasks = []

    for batch in batches:
        tasks.append(process(batch))

    return await asyncio.gather(*tasks)


