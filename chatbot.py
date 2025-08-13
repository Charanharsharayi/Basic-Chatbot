from openai import OpenAI

client = OpenAI(api_key = "YOUR_API_KEY")


def chat_with_bot(prompt):
    response = client.chat.completions.create(
        model = "gpt-3.5-turbo",
        messages = [{"role" : "user", "content" : prompt}]
    )
    return response.choices[0].message.content.strip()

if __name__ == "__main__":
    while True:
        userInput = input("You: ")
        if userInput.lower() in ["exit", "bye", "goodbye", "quit", "stop", "break", "leave"]:
            break
        response = chat_with_bot(userInput)
        print("Chatbot: ", response)