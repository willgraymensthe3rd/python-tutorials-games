# === MINI CHATBOT ===

# This is the "brain" — a set of rules
responses = {
    "hello": "Hi there! 👋",
    "how are you": "I'm just code, but I'm feeling functional!",
    "bye": "Goodbye! 👋 Take care.",
}

print("Mini Chatbot 🤖 (type 'bye' to exit)")
print("------------------------------------")

while True:
    # Get user input
    user_input = input("You: ").strip().lower()

    # If the user says bye, end the loop
    if user_input == "bye":
        print("Bot:", responses["bye"])
        break

    # If the input matches something in our "brain"
    elif user_input in responses:
        print("Bot:", responses[user_input])

    # If the bot doesn't understand
    else:
        print("Bot: Sorry, I don't understand that yet.")
