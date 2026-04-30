from app.chat_service import ChatService

def main():
    chat_service = ChatService()
    print("Chatbot started. Type exit to quit \n")
    while True:
        user_message = input('You: ')
        if user_message.lower() == 'exit':
            print('Goodbye')
            break
        reply = chat_service.send_message(user_message)
        print(f'Bot: {reply}\n')

if __name__ == "__main__":
    main()
