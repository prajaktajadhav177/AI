# Simple Chatbot

print("Chatbot: Hello!")

name = input("Enter your name: ")

print("Chatbot: Hello", name)

while True:
    msg = input("You: ").lower()

    if msg == "hi":
        print("Chatbot: Hello!")

    elif msg == "how are you":
        print("Chatbot: I am fine!")

    elif msg == "thanks":
        print("Chatbot: Welcome!")

    elif msg == "bye":
        print("Chatbot: Goodbye!")
        break

    else:
        print("Chatbot: Sorry, I don't understand.")
