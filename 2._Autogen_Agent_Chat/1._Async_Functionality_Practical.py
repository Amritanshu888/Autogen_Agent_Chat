#!/usr/bin/env python
# coding: utf-8

# # Async Functionality in Python

# #### We want to have coffee and bagel in the morning after waking up

# ## Synchronous or Normal Version
# 

# In[5]:


import time
def brew_coffee():
    print("Brewing Coffee")
    time.sleep(3) # 3 Minutes
    print("Coffee Ready")

def toast_bagel():
    print("Toasting Bagel")
    time.sleep(2) # 2 Minutes
    print("Bagel Ready")


def main():
    start = time.time()

    coffee = brew_coffee()
    # time.sleep(2)
    bagel = toast_bagel()

    end = time.time()


    print(f"Time : {end - start:.2f} minutes")

main()


# ## Asynchronous Version

# In[8]:


import asyncio
import time

async def brew_coffee():
    print("Starting Brewing Coffee")
    await asyncio.sleep(3)
    print("Coffee Ready")

async def toast_bagel():
    print("Start Toasting bagel")
    await asyncio.sleep(2)
    print("Bagel Ready")


async def main():
    start = time.time()

    coffee = brew_coffee()
    bagel = toast_bagel()

    results = await asyncio.gather(coffee,bagel)

    end = time.time()

    print(f"Time : {end - start:.2f} minutes")


await main()


# 

# ## With Tasks

# In[10]:


import asyncio
import time

async def brew_coffee_async():
    print("Starting Brewing Coffee")
    await asyncio.sleep(3)
    print("Coffee Ready")

async def toast_bagel_async():
    print("Start Toasting bagel")
    await asyncio.sleep(2)
    print("Bagel Ready")

async def main_individual():
    start = time.time()
    coffee_task = asyncio.create_task(brew_coffee_async())
    bagel_task = asyncio.create_task(toast_bagel_async())

    coffee = await coffee_task
    bagel = await bagel_task

    end = time.time()
    print(f"Time : {end - start:.2f} minutes")


await (main_individual())


