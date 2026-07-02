from django.urls import path
from . import views

urlpatterns = [

    path(
        "",
        views.new_chat,
        name="new_chat"
    ),

    path(
        "new/",
        views.new_chat,
        name="new_chat"
    ),

    path(
        "chat/<int:session_id>/",
        views.chatbot_page,
        name="chatbot_page"
    ),

    path(
        "send/",
        views.chatbot,
        name="chatbot"
    ),

]