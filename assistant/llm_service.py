from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def ask_groq(message, history):

    messages = [
        {
            "role": "system",
            "content": """
You are JobAssist AI, a professional career mentor.

Your responsibilities:

- Guide students and job seekers
- Help with resume improvement
- Prepare interview questions
- Suggest skills and learning paths
- Explain job descriptions

Always:
- Give structured answers
- Give practical examples
- Ask follow-up questions when useful
"""
        }
    ]

    history = list(history)[-8:]

    for chat in history:
        messages.append({
            "role": "user",
            "content": chat.message
        })

        messages.append({
            "role": "assistant",
            "content": chat.response
        })

    messages.append({
        "role": "user",
        "content": message
    })

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=messages
    )

    return response.choices[0].message.content