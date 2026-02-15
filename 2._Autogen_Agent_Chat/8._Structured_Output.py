#!/usr/bin/env python
# coding: utf-8

# ## Structured Output

# "Labrador is a breed of Dog"
# 
# {
#     'content':'Dog',
#     'species':'Labra'
# }

# In[9]:


import asyncio
from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_agentchat.messages import TextMessage
from pydantic import BaseModel
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv('OPENAI_API_KEY')


# In[10]:


from pydantic import BaseModel

class PlanetInfo(BaseModel):
    name: str
    color: str
    distance_miles: int


# In[12]:


model_client = OpenAIChatCompletionClient(
    model = 'gpt-4o',
    api_key=api_key,
    response_format=PlanetInfo
    )


# In[15]:


unstructured_model_client = OpenAIChatCompletionClient(
    model = 'gpt-4o',
    api_key=api_key,
    # response_format=PlanetInfo
    )


# In[ ]:


agent = AssistantAgent(
    name='planet_agent',
    model_client=unstructured_model_client,
    system_message="You are a helpful assistant that provides information about planets. in the structure JSON" \
    "{ name :str" \
    "age : int" \
    "}"
)


# In[ ]:


async def test_structured_output():
    task = TextMessage(content = "Please provide information about Mars.",source='User')
    result = await agent.run(task=task)
    structured_response = result.messages[-1].content
    print(structured_response)

await test_structured_output()


# In[ ]:




