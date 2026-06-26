def chatbot():
    print("=" * 50)
    print("🤖 Rule-Based AI Chatbot")
    print("Type 'bye' to exit.")
    print("=" * 50)

    while True:
        user = input("\nYou: ").strip().lower()

        # Exit
        if user in ["bye", "exit", "quit"]:
            print("Bot: Goodbye! Have a great day. 👋")
            break

        # Greetings
        elif user in ["hi", "hello", "hey"]:
            print("Bot: Hello! How can I help you today?")

        # Name
        elif "your name" in user:
            print("Bot: I am a Rule-Based AI Chatbot.")

        # How are you
        elif "how are you" in user:
            print("Bot: I'm doing great! Thanks for asking.")

        # Internship
        elif "internship" in user:
            print("Bot: I am here to help you with your internship project.")

        # Time
        elif "time" in user:
            from datetime import datetime
            print("Bot:", datetime.now().strftime("%I:%M %p"))

        # Date
        elif "date" in user:
            from datetime import datetime
            print("Bot:", datetime.now().strftime("%d-%m-%Y"))

        # Help
        elif "help" in user:
            print("Bot: You can ask me about my name, date, time, or say hello.")

        # Thank you
        elif "thank" in user:
            print("Bot: You're welcome! 😊")

        # Default
        else:
            print("Bot: Sorry, I don't understand that. Try another question.")

if __name__ == "__main__":
    chatbot()