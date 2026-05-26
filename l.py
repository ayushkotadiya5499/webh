# import langchain_visualizer
import asyncio
# from langchain.agents import initialize_agent, load_tools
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
llm = ChatGroq(temperature=0.7,api_key=os.getenv('GROQ_API'),model=os.getenv('model'))

x=llm.invoke('what is capital of india',config={'callbacks':[langfuse_handler]})

# langchain_visualizer.visualize(search_agent_demo)

print(x.content)
langfuse.flush()