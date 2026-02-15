#!/usr/bin/env python
# coding: utf-8

# # Using Tools with our Autogen Agent
# 

# Its like giving our assistant a toolbox to solve the problems.

# In[6]:


from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv('OPENAI_API_KEY')
model_client = OpenAIChatCompletionClient(model='gpt-4', api_key=api_key)


# # Tools
# 
# 'What's the weather in new York'
# 
# Special Functions that let the agents do things like fetch data, calculate numbers or even call external services.
# 
# WIthout tools, agent can only chat. With tools, they can act.

# In[11]:


def get_weather(city:str) -> str:
    """
    Fetches the weather for a given city.
    This is a placeholder function and should be replaced with actual weather fetching logic.
    For example, you could use a weather API to get real-time data.
    :param city: Name of the city to fetch weather for.
    :return: Weather information as a string.
    """
    # Placeholder function to simulate weather fetching
    return f"The weather in {city} is sunny with a high of 35°C."


# In[19]:


assistant = AssistantAgent(
    name = 'weather_assistant',
    model_client=model_client,
    system_message='You are a weather assistant, Use the get_weather tool when asked about the weather in a city.',
    tools= [get_weather]
)


# In[20]:


async def test_weather_tool():
    result = await assistant.run(task = 'What is the weather in New York?')
    print(result.messages[-1].content)


# In[21]:


await test_weather_tool()


# In[ ]:




