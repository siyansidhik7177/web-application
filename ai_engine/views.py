from django.http import JsonResponse
from .chatbot import get_response
from .models import ChatHistory
from django.shortcuts import render

def chatbot_page(request):

    return render(
        request,
        "chatbot.html"
    )



def chatbot(request):

    message = request.GET.get("message")


    if message:

        answer = get_response(message)


        ChatHistory.objects.create(

            message=message,

            response=answer

        )


        return JsonResponse({

            "user": message,

            "answer": answer

        })


    return JsonResponse({

        "error": "No message provided"

    })