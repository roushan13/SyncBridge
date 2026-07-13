import asyncio
import aiohttp
import time
import pandas as pd
from fastapi import FastAPI



async def fetch_cat(url_D):
    async with aiohttp.ClientSession() as session:

        # Fetch image URL
        async with session.get(url_D) as response:
            if response.status != 200:
                print("Failed to fetch cat image.")
                return

            data = await response.json()   
            df_data=pd.DataFrame(data)    
        return df_data
    
async def fetch_dog(url_D):
    async with aiohttp.ClientSession() as session:
        # Fetch api data
        async with session.get(url_D) as response:
            if response.status != 200:
                print("Failed to fetch dog image.")
                return

            data = await response.json()  
            df_data=pd.DataFrame(data)    
        return df_data 
        
app = FastAPI()
# @app.get("/main")    
@app.get("/")    

async def main():
    # print(time.ctime())
    cat,dog=await asyncio.gather(
     fetch_cat("https://api.thecatapi.com/v1/images/search"),
     fetch_dog("https://api.thedogapi.com/v1/images/search")    
    )
    combined_df = pd.concat([cat, dog], ignore_index=True)
    return combined_df.to_dict(orient="records")
    # print(combined_df["url"][0])
    # print(time.ctime())


# @app.get("/")
# async def home():
#     return {"message": "Welcome to my API!"}
    


    