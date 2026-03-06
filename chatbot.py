import ollama
import json

print("Ollama Chatbot (type 'exit' to quit)\n")

messages = []

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Bot: Goodbye!")
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    response = ollama.chat(
        model="phi3",
        messages=messages
    )

    bot_reply = response["message"]["content"]

    print("Bot:", bot_reply)

    messages.append({
        "role": "assistant",
        "content": bot_reply
    })

    # optional: print full response as JSON
    # print(json.dumps(response, indent=2))