# DecodeLabs Internship - Project 1
# Rule-Based AI Chatbot

# Knowledge base: user input -> intent
knowledge_base = {
    "hello": "greeting",
    "hi": "greeting",
    "hey": "greeting",

    "how are you": "wellbeing",

    "what is your name": "name",
    "who are you": "name",

    "what is ai": "ai",
    "what is artificial intelligence": "ai",

    "help": "help",
    "what can you do": "help",

    "thank you": "thanks",
    "thanks": "thanks"
}

# Responses for each intent
responses = {
    "greeting": "Hello! 👋 I'm your rule-based AI chatbot. How can I help you?",

    "wellbeing": "I'm doing great! Thanks for asking. 😊",

    "name": "I'm DecodeBot, a simple rule-based AI chatbot.",

    "ai": "Artificial Intelligence (AI) is the field of creating machines that can perform tasks that normally require human intelligence.",

    "help": "I can respond to greetings, answer basic AI questions, tell you my name, and respond to simple conversations.",

    "thanks": "You're welcome! 😊"
}

# Welcome message
print("=" * 50)
print("🤖 Welcome to DecodeBot!")
print("Type 'bye', 'exit', or 'quit' to close the chatbot.")
print("=" * 50)

# Continuous chatbot loop
while True:

    # Get user input and sanitize it
    user_input = input("You: ").strip().lower()

    # Exit strategy
    if user_input in {"bye", "exit", "quit"}:
        print("DecodeBot: Goodbye! Have a great day! 👋")
        break

    else:
        # Find the matching intent
        intent = knowledge_base.get(user_input)

        # Respond if the input is recognized
        if intent:
            response = responses.get(
                intent,
                "Sorry, I don't have a response for that."
            )
            print("DecodeBot:", response)

        # Fallback for unknown input
        else:
            print(
                "DecodeBot: Sorry, I don't understand that yet. "
                "Try 'help' to see what I can do."
            )