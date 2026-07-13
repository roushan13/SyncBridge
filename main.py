import asyncio
import aiohttp
import time

AP_url=[]
async def fetch_cat(url_D):
    async with aiohttp.ClientSession() as session:

        # Fetch image URL
        async with session.get(url_D) as response:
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

        print("cat image downloaded successfully!")
        return data
    
async def fetch_dog(url_D):
    async with aiohttp.ClientSession() as session:

        # Fetch image URL
        async with session.get(url_D) as response:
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

            with open("dog.jpg", "wb") as f:
                f.write(await response.read())

        print("Dog image downloaded successfully!")
        return data
async def main():
    print(time.ctime())
    await asyncio.gather(
     fetch_cat("https://api.thecatapi.com/v1/images/search"),
     fetch_dog("https://api.thedogapi.com/v1/images/search")
)
    
    # c_data=await fetch_cat("https://api.thecatapi.com/v1/images/search")
    # d_data=await fetch_dog("https://api.thedogapi.com/v1/images/search")
    

if __name__ == "__main__":
    asyncio.run(main())
    print(time.ctime())