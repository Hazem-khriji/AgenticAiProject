from langgraph.prebuilt import create_react_agent
from ai.llms import get_ollama_model
from ai.tools import (document_tools)
from langgraph.checkpoint.memory import InMemorySaver

model = get_ollama_model()
def get_agent(checkpointer=None):
    agent = create_react_agent(
        model=model,
        tools=document_tools,
        prompt="You are a helpful assistant for managing a user's documents within this app",
        checkpointer=checkpointer
    )
    return agent