#!/usr/bin/env python
# coding: utf-8

# # Messages in Autogen v0.4

# We can imaging messages as the way agent communicate - text our Friend. 
# 
# When we communicate with the agents -----> sending a message
# when it responds ---> it too sends a message
# 
# TextMessage 
# ImageMessage
# ToolMessage
# 

# In[1]:


import asyncio
from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_agentchat.messages import TextMessage,MultiModalMessage
from autogen_core import Image as AGImage

from PIL import Image
from io import BytesIO
import requests
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
if api_key is None:
    raise ValueError("OPENAI_API_KEY environment variable is not set.")
model_client = OpenAIChatCompletionClient(model='gpt-4o',api_key=api_key)


# # Simplest Type of Message - TextMessage

# In[2]:


agent = AssistantAgent(
    name = "text_agent",
    model_client=model_client,
    system_message='You are a helpful assistant. answer question accurately'
)


# In[3]:


async def test_text_messages():
    text_msg = TextMessage(content = 'What is the capital of USA?', source='user')
    result = await agent.run(task=text_msg)
    print(result.messages[-1].content)

await test_text_messages()


# ## Multi Modal Messages

# In[6]:


async def test_multi_modal():

    response = requests.get('https://picsum.photos/id/237/200/300') # 23 for the image of folks
    pil_image = Image.open(BytesIO(response.content))
    ag_image = AGImage(pil_image)

    multi_modal_msg = MultiModalMessage(
        content = ['What is in the image?',ag_image],
        source='user'
    )

    result = await agent.run(task=multi_modal_msg)
    print(result.messages[-1].content)


await test_multi_modal()


# In[ ]:




