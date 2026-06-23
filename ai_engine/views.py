from django.http import JsonResponse
from .chatbot import get_response
from .models import ChatHistory



def chatbot(request):

    message = request.GET.get("message")


    # Get previous conversations
    history = ChatHistory.objects.all().order_by("-created_at")[:5]


    # Send message + history to Groq
    answer = get_response(
        message,
        history
    )


    # Save current conversation
    ChatHistory.objects.create(

        message=message,

        response=answer

    )


    return JsonResponse({

        "user": message,

        "answer": answer

    })