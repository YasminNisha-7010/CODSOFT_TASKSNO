
print("Welcome to Chatbot!")
print("You can start chatting with me.")

while True:
    user = input("You: ").lower()

    if user == "hello":
        print("Bot: Hello! How are you?")

    elif user == "hi":
        print("Bot: Hi! Nice to meet you.")

    elif user == "how are you":
        print("Bot: I am fine. Thank you!")

    elif user == "what is your name":
        print("Bot: I am Chatbot.")

    elif user == "what can you do":
        print("Bot: I can answer simple questions.")

    elif user == "bye":
        print("Bot: Goodbye! Have a nice day!")
        break

    else:
        print("Bot: Sorry, I don't understand.")
