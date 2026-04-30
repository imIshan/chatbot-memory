from app.config import OLLAMA_BASE_URL, OLLAMA_MODEL
from ollama import Client

client = Client(host=OLLAMA_BASE_URL)

def ask_ollama(user_message: str) -> str:
    response = client.chat(model=OLLAMA_MODEL, 
                           messages=[
                               {
                                   'role': 'user',
                                    'content' : user_message
                               }
                           ])
    return response['message']['content']