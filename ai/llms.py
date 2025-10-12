
#from langchain_community.chat_models import ChatOllama
#from langchain_community.llms import Ollama
from langchain_ollama import ChatOllama

def get_ollama_model():
    return ChatOllama(
        model="llama3.2"
    )
