#!/usr/bin/env python
# coding: utf-8

# # Using Autogen with OpenRouter API ( Free API Key :) 

# 1. OpenAI
# 2. Local ollama setup (llama or mistral)
# 

# In[11]:


import asyncio
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.teams import SelectorGroupChat
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_agentchat.conditions import TextMentionTermination
from dotenv import load_dotenv
import os

# Load API key
load_dotenv()


# In[ ]:


open_router_api_key ='' 


# In[17]:


open_router_model_client =  OpenAIChatCompletionClient(
    base_url="https://openrouter.ai/api/v1",
    model="deepseek/deepseek-r1-0528:free",
    api_key = open_router_api_key,
    model_info={
        "family":'deepseek',
        "vision" :True,
        "function_calling":True,
        "json_output": False
    }
)


# In[18]:


assistant_agent1 = AssistantAgent(
    name = 'helpful_agent',
    model_client = open_router_model_client,
    system_message='You are a helpful assistant Agent'
)


# In[19]:


result = await assistant_agent1.run(task = 'Hey how are you today ?')
print(result.messages)


# In[16]:


result.messages[-1].content


# In[ ]:




