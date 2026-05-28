print("=== AI Study Assistant Chatbot===")
print("Type 'exit' to stop the Chatbot")
while True:
    user = input("\nYou:").lower()
    if user == "exit":
        print("Chatbot:Goodbye!")
        break
    elif "python" in user:
        print("Chatbot: Python is a programming language.")
    elif "ai" in user:
        print("Chatbot: AI means Artificial Intelligence.")
    elif "loop" in user:
        print("Chatbot: Loop is used to repeat instructions.")
    elif "hello" in user:
        print("Chatbot: Hello! How can I help you?")
    else:
        print("Chatbot: Sorry, I don't understand")
