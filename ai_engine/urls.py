from django.urls import path
from .views import chatbot, chatbot_page


urlpatterns = [

    

    path(
        "",
        chatbot_page
    ),

    path(
        "chat/",
        chatbot
    )

]