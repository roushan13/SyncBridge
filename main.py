import asyncio
import aiohttp
import time

AP_url=[]
async def fetch_and_download():
    async with aiohttp.ClientSession() as session:

        # Fetch image URL
        async with session.get("https://api.thecatapi.com/v1/images/search") as response:
            if response.status != 200:
                print("Failed to fetch cat image.")
                return

            data = await response.json()
            image_url = data[0]["url"]
            

        # Download image
        async with session.get(image_url) as response:
            if response.status != 200:
                print("Failed to download image.")
                return

            with open("cat.jpg", "wb") as f:
                f.write(await response.read())

        print("Image downloaded successfully!")
        return data
    
async def main():
    cat_data=await fetch_and_download()
    print(cat_data)

if __name__ == "__main__":
    asyncio.run(main())
    print(time.ctime())