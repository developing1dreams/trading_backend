import asyncio
import httpx
import random

# URL of your local FastAPI server
BASE_URL = "http://127.0.0.1:8000"

async def trigger_trades():
    async with httpx.AsyncClient() as client:
        while True:
            # Trigger /buy endpoint
            buy_response = await client.get(f"{BASE_URL}/buy")
            print(f"Buy inserted: {buy_response.json()}")

            # Trigger /sell endpoint
            sell_response = await client.get(f"{BASE_URL}/sell")
            print(f"Sell inserted: {sell_response.json()}")

            # Wait for random 5-10 seconds before next trigger
            sleep_time = random.randint(5, 10)
            print(f"Waiting {sleep_time} seconds for next trades...\n")
            await asyncio.sleep(sleep_time)

if __name__ == "__main__":
    asyncio.run(trigger_trades())
 