from app.ollama_client import ask_ollama

def main():
    user_message = input("You: ")
    reply = ask_ollama(user_message)
    print(f"Bot: {reply}")

if __name__ == "__main__":
    main()
