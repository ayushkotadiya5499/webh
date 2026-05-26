from langchain.agents import create_agent
import asyncio
from langchain_groq import ChatGroq
from langfuse import Langfuse,get_client
from langfuse.langchain import CallbackHandler
from dotenv import load_dotenv
import os 
load_dotenv()

Langfuse(
    public_key=os.getenv("public_key"),
    secret_key=os.getenv("secret_key"),
    host="https://cloud.langfuse.com"  # Optional: defaults to https://cloud.langfuse.com
)

langfuse=get_client()
langfuse_handler=CallbackHandler()

model= ChatGroq(temperature=0.7,api_key=os.getenv('GROQ_API'),model=os.getenv('model'))


def get_weather(city:str):

    "this give city weather"
    return  f"weather of this {city} is ****** 25 c ***********"


agent=create_agent(model=model,tools=[get_weather],system_prompt='you are expert in chatbot')
question="what is capital of india and give me weather info also "

x=agent.invoke({'messages':[{'role':'user','content':question}]},config={'callbacks':[langfuse_handler]})

print(x)
print('=='*20)
print(x['messages'][-1].content)