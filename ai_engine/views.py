from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required

from .models import ChatHistory, ChatSession
from .chatbot import get_response

from .models import ChatSession

@login_required
def new_chat(request):

    ChatSession.objects.filter(
        user=request.user,
        title="New Chat",
        messages__isnull=True
    ).delete()

    session = ChatSession.objects.create(
        user=request.user,
        title="New Chat"
    )

    return redirect(
        "chatbot_page",
        session_id=session.id
    )

@login_required
def chatbot_page(request, session_id):

    session = get_object_or_404(
        ChatSession,
        id=session_id,
        user=request.user
    )

    sessions = ChatSession.objects.filter(
        user=request.user
    ).order_by("-created_at")

    chats = ChatHistory.objects.filter(
        session=session
    ).order_by("created_at")

    return render(
        request,
        "chatbot.html",
        {
            "session": session,
            "sessions": sessions,
            "chats": chats,
        }
    )


@login_required
def chatbot(request):

    message = request.GET.get("message")

    session_id = request.GET.get("session")

    session = get_object_or_404(
        ChatSession,
        id=session_id,
        user=request.user
    )

    history = ChatHistory.objects.filter(
        session=session
    ).order_by("-created_at")[:10]

    answer = get_response(
        message,
        history
    )

    if session.title == "New Chat":

        session.title = " ".join(message.split()[:5])

        session.save()

    ChatHistory.objects.create(

        user=request.user,

        session=session,

        message=message,

        response=answer

    )

    return JsonResponse({

        "answer": answer

    })