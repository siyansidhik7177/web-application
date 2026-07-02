from .llm_service import ask_groq



def get_response(message, history):

    return ask_groq(
        message,
        history
    )