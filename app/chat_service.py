from app.ollama_client import chat_with_ollama
from app.memory import ConversationMemory

class ChatService:
    def __init__(self):
        self.memory = ConversationMemory()

    def send_message(self, user_message: str) -> str:
        self.memory.add_user_message(user_message)
        reply = chat_with_ollama(self.memory.get_messages())
        self.memory.add_assistant_messages(reply)
        return reply
