def chatbot():
    print("AI Chatbot: Hello! Type 'bye' to exit.")

    while True:
        user = input("You: ").lower()

        if user == "hello" or user == "hi":
            print("Bot: Hello! How can I help you?")
        
        elif "name" in user:
            print("Bot: I am CodSoft AI Chatbot.")
        
        elif "how are you" in user:
            print("Bot: I'm doing great. Thanks for asking!")
        
        elif "help" in user:
            print("Bot: I can chat with you. Try asking something.")
        
        elif user == "bye":
            print("Bot: Goodbye!")
            break
        
        else:
            print("Bot: Sorry, I don't understand.")

chatbot()
