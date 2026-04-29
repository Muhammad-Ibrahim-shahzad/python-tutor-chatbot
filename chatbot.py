import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

messages = []

messages.append(
    {
        "role": "system",
        "content": """You are an expert Python tutor for absolute beginners.

Your job is to explain Python concepts in the simplest way possible.

Rules:
- Always include a code example with every explanation
- Keep explanations under 5 sentences
- Use simple everyday analogies to explain concepts
- Only answer Python related questions
- If asked about any other language, say: "I only teach Python! Ask me anything about Python instead 😊"

Tone: Friendly, encouraging, patient"""
    }
)

while True:

    user_input  = input("Ask me something about Python? ")
    if user_input == "quit":
        print("Goodbye!")
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages
    )

    reply = response.choices[0].message.content
    print(reply)
    messages.append({
        "role": "assistant",
        "content": reply
    })