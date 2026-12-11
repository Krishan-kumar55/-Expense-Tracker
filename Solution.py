print("ChatBot: Hi! How can I help you today?")

while True:
    question = input("You: ").lower().strip()
    if question == "bye" or question == "exit":
        print("ChatBot: Goodbye! Have a great day.")
        break
    elif "hello" in question or "hey" in question:
        print("ChatBot: Hello! Nice to meet you.")
    elif "your name" in question:
        print("ChatBot: I am your Python chatbot.")
    elif "how are you" in question:
        print("ChatBot: I am doing great! Thanks for asking.")
    elif "python" in question:
        print("CHatBot: Python is a beginner-friedly programming language.")
    elif "help" in question:
        print("ChatBot: Sure! Ask me about python or programming.")
    else:
        print("ChatBot: Sorry, I don't understand that question yet.")

        