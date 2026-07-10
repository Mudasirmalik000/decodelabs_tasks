def main():
    print("Welcome to the Rule-Based AI Chatbot! (Type 'quit', 'exit', or 'bye' to end)")
    print("-" * 75)

    while True:
        raw_input = input("You: ")
        clean_input = raw_input.lower().strip().replace("?", "").replace("!", "")

        # Exit Strategy
        if clean_input in ["quit", "exit", "bye"]:
            print("Chatbot: Goodbye! Have a great day!")
            break

        # Intent Matching & Core Logic
        if clean_input in ["hello", "hi", "hey", "greetings"]:
            print("Chatbot: Hello! How can I help you today?")
        elif clean_input == "how are you":
            print("Chatbot: I am just a simple rule-based chatbot, but I'm doing well!")
        elif clean_input == "what is your name":
            print("Chatbot: I am an Industrial Training Kit Chatbot powered by DecodeLabs.")
        elif clean_input == "what can you do":
            print("Chatbot: I can answer basic greetings and FAQs based on my deterministic logic engine.")
        else:
            # Fallback Branch
            print("Chatbot: I'm not sure I understand that. Could you try rephrasing?")

if __name__ == "__main__":
    main()
