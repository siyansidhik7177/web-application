
from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from assistant import views
from assistant.views import home, dashboard, auth_page, register
from assistant.views import delete_user
from django.conf import settings
from django.conf.urls.static import static
from assistant.views import email_generator
from assistant.views import (
    home,
    dashboard,
    auth_page,
    register,
    admin_dashboard,
    email_generator,
    resume_analysis
)
urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),

    # Home
    path('', home, name='home'),

    # Auth Page
    path('auth/', auth_page, name='auth'),
    
    #chatbot
    path("chatbot/new/", views.new_chat, name="new_chat"),

    # Login
    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='login_registration.html'
        ),
        name='login'
    ),

    # Register
    path('register/', register, name='register'),

    # Logout
    path(
        'logout/',
        auth_views.LogoutView.as_view(next_page='auth'),
        name='logout'
    ),

    # Dashboard
    path('dashboard/', dashboard, name='dashboard'),
    #admin dashboard
path(
    'admin-dashboard/',
    admin_dashboard,
    name='admin_dashboard'
),

#delete user

path(
    'delete-user/<int:user_id>/',
    delete_user,
    name='delete_user'
),

# email generator
path(
    'email-generator/',
    email_generator,
    name='email_generator'
),
# resume analysis
path(
    "resume-analysis/",
    resume_analysis,
    name="resume_analysis"
),
# Chatbot
path(
    "chatbot/new/",
    views.new_chat,
    name="new_chat"
),

path(
    "chatbot/chat/<int:session_id>/",
    views.chatbot_page,
    name="chatbot_page"
),

path(
    "chatbot/send/",
    views.chatbot,
    name="chatbot"
),
]

# Media files
urlpatterns += static(
    settings.MEDIA_URL,
    document_root=settings.MEDIA_ROOT
)