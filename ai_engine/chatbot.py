from .llm_service import ask_groq


def get_response(message):

    return ask_groq(message)