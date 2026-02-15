#!/usr/bin/env python
# coding: utf-8

# # Configuring LLMs in AutoGen v0.4  
# Starting with OpenAI’s GPT-4.  

# https://microsoft.github.io/autogen/stable/user-guide/agentchat-user-guide/tutorial/models.html

# In[ ]:


# Fill the Chat GPT / OpenAI code here


# ## Gemini

# In[8]:


from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv('GEMINI_KEY')


# In[ ]:


api_key


# In[12]:


from autogen_core.models import UserMessage
from autogen_ext.models.openai import OpenAIChatCompletionClient

model_client = OpenAIChatCompletionClient(
    model="gemini-1.5-flash-8b",
    api_key=api_key,
)

response = await model_client.create([UserMessage(content="Who are you?", source="user")])
print(response.content)


# In[ ]:




