from app.config import OLLAMA_BASE_URL, OLLAMA_MODEL
from ollama import Client

client = Client(host=OLLAMA_BASE_URL)

def chat_with_ollama(messages: list[dict]) -> str:
    response = client.chat(model=OLLAMA_MODEL, messages=messages)
    return response['message']['content']