import re

def get_response(message):
    text = message.lower().strip()

    if re.search(r"\b(hi|hello|hey)\b", text):
        return "Hello! How can I help you today?"

    elif re.search(r"\b(how are you|how r u)\b", text):
        return "I am doing well, thank you for asking!"

    elif re.search(r"\b(your name|who are you)\b", text):
        return "I am CodSoftBot, a simple rule-based chatbot."

    elif re.search(r"\b(help|support)\b", text):
        return "You can greet me, ask my name, ask how I am, or say goodbye."

    elif re.search(r"\b(thank you|thanks)\b", text):
        return "You're welcome!"

    elif re.search(r"\b(bye|goodbye|exit|quit)\b", text):
        return "Goodbye! Have a great day."

    return "Sorry, I did not understand that. Type 'help' to see what you can ask."


print("CodSoftBot: Hello! Type 'bye' to end the chat.")

while True:
    user_message = input("You: ")
    response = get_response(user_message)
    print("CodSoftBot:", response)

    if user_message.lower() in ["bye", "goodbye", "exit", "quit"]:
        break