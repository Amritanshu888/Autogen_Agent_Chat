#!/usr/bin/env python
# coding: utf-8

# # Introduction to AgentChat API with First AssistantAgent  
# We’ll use the AgentChat API to create a simple `AssistantAgent` and explore its capabilities.  

# In[5]:


from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv('OPENAI_API_KEY')


# In[7]:


model_client = OpenAIChatCompletionClient(model = 'gpt-4',api_key=api_key)


# ## Creating Our First AssistantAgent  
# The `AssistantAgent` is a versatile agent for conversations, powered by AgentChat.  

# In[9]:


assistant = AssistantAgent(name = "assistant",model_client=model_client)


# ## Testing the AssistantAgent  
# We’ll use the `run` method to send a task and get a response.  

# In[10]:


result = await assistant.run(task="What's the capital of France ?")

print(result)


# In[11]:


print(result.messages)


# In[13]:


print(result.messages[-1].content)


# In[ ]:




