print("Hello! I am Chatter your simple chatbot ")
print("Type 'bye' to end the chat.\n")

while True:
    user = input("User: ")
    user = user.lower()

    if user == "hi" or user == "hello" or user == "hey":
        print("Chatter: Hello there! How are you?")
    elif "your name" in user:
        print("Chatter: I am a simple chatbot created using Python.")
    elif "how are you ?" in user:
        print("Chatter: I am doing great! Thanks for asking.")
    elif "fine" in user or "good" in user:
        print("Chatter: Nice to hear that!")
    elif "thank" in user:
        print("Chatter: You're welcome!")
    elif user == "bye" or user == "exit" or user == "quit":
        print("Chatter: Goodbye! Have a nice day.")
        break
    else:
        print("Chatter: Sorry, currently I am still learning. Try saying hello or ask my name.")
