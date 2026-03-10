from groq import Groq
Client = Groq(api_key="your_api_key")

def chat():
    history = [
    {
        "role": "system",
        "content": "You are a sentiment classifier. Return ONLY one word: Positive, Negative, or Neutral."
    }
]
    print("groq bot is ready .. type quit to exit")

    while True:
        user_input = input("You: ")
        if user_input.lower() == "quit":
            print("Goodbye!")
            break
        if not user_input:
            continue

        history.append({"role": "user", "content": user_input})
        response = Client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=history,
            max_tokens=1000,

        )

        reply = response.choices[0].message.content
        history.append({"role": "assistant", "content": reply})
        print(f"Groq Bot: {reply}")

if __name__ == "__main__":
    chat()



