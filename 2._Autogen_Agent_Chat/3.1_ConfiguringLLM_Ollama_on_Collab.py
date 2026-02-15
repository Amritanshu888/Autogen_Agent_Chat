#!/usr/bin/env python
# coding: utf-8

# **NOTE:Make sure you are on GPU, then only the response will be faster**

# ## Please run this on Google Colab with T4 GPU selected

# In[1]:


get_ipython().system('pip install colab-xterm #https://pypi.org/project/colab-xterm/')
get_ipython().run_line_magic('load_ext', 'colabxterm')


# **NOTE: Make sure you are running the below command inside Xterm**

# In[2]:


get_ipython().run_line_magic('xterm', '')

# When the terminal open
# Run curl -fsSL https://ollama.com/install.sh | sh
# RUn "ollama serve"


# In[3]:


get_ipython().system(' ollama list')


# In[4]:


get_ipython().system(' ollama pull tinyllama')


# In[7]:


get_ipython().system(' curl http://localhost:11434/api/generate -d \'{"model": "tinyllama", "prompt": "Who are you?", "stream" : false }\'')


# In[6]:


get_ipython().system(' curl http://localhost:11434/api/generate -d \'{"model": "tinyllama", "prompt": "Why is the sky blue?", "stream" : false }\'')


# In[ ]:





# In[9]:


import requests

# URL of the Ollama API endpoint
url = "http://localhost:11434/api/generate"

# JSON data to send in the request
data = {
    "model": "tinyllama",
    "prompt": "Capital of France?",
    "stream": False,
}

# Headers specifying content type
headers = {
    "Content-Type": "application/json"
}

# Sending POST request to the API
response = requests.post(url, json=data, headers=headers)

# Checking if the request was successful (status code 200)
if response.status_code == 200:
    print("Response from ollama: \n")
    value = response.json()
    print("The value type of response: ", type(value))
    # print(response.json())
    print(value["response"])

else:
    print(f"Error: {response.status_code} - {response.text}")


# In[11]:


get_ipython().system('pip install autogen_agentchat autogen_ext tiktoken dotenv autogen_core')


# In[13]:


get_ipython().system('pip install -U "autogen-ext[ollama]"')


# In[18]:


from autogen_core.models import UserMessage
from autogen_ext.models.ollama import OllamaChatCompletionClient

# Assuming your Ollama server is running locally on port 11434.
ollama_model_client = OllamaChatCompletionClient(model="tinyllama")

response = await ollama_model_client.create([UserMessage(content="What is the capital of India?", source="user")])
print(response)


# In[20]:


from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.ollama import OllamaChatCompletionClient

assistant = AssistantAgent(name = "assistant",model_client=ollama_model_client)

result = await assistant.run(task="What's the capital of India ?")

print(result.messages)


# In[ ]:




