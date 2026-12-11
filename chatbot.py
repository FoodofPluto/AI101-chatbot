def simple_chatbot():
    print("Hi, I'm a simple chatbot. Type 'quit' to exit.")

    while True:
        user_input = input("You: ").lower().strip()
        
        # Exit condition
        if user_input in ["quit", "exit", "bye"]:
            print("Chatbot: Goodbye! Have a great day!")
            break

        # Greetings
        elif any(greeting in user_input for greeting in ["hello", "hi", "hey", "greetings"]):
            print("Chatbot: Hello! How can I help you today?")

        # How are you?
        elif "how are you" in user_input or "how do" in user_input:
            print("Chatbot: I am well, thank you!")

        # Name inquiry
        elif "name" in user_input:
            print("Chatbot: I'm your friendly Python Chatbot!")
        
        # Weather (simulated response)
        elif "weather" in user_input:
            print("Chatbot: I can't check real weather, but I hope it's sunny where you are!")

        # Typo in greeting
        elif user_input in ["helo", "helllo", "heello"]:
            print("Chatbot: This looks like a typo! Helllo right back to you!")

        # Incorrect Context
        elif "time" in user_input:
            print("Chatbot: Yes, this time it will work!")
        
        # Default response
        else:
            print("Chatbot: Sorry, I don't understand that. Type 'quit' to exit.")

if __name__ == "__main__":
    simple_chatbot()