# from django.contrib import admin
# from django.urls import path
# from django.contrib.auth import views as auth_views
# from assistant.views import home, dashboard, auth_page, register

# urlpatterns = [
#     path('admin/', admin.site.urls),
    
#     # Home page
#     path('', home, name='home'),

#     # Dashboard
#     path('dashboard/', dashboard, name='dashboard'),

#     # Login/Register page
#     path('auth/', auth_page, name='auth'),

#     # Login
#     path(
#         'login/',
#         auth_views.LoginView.as_view(
#             template_name='login_registration.html'
#         ),
#         name='login'
#     ),

#     # Register
#     path('register/', register, name='register'),

#     # Logout
#     path(
#         'logout/',
#         auth_views.LogoutView.as_view(next_page='auth'),
#         name='logout'
#     ),
    
# ]
# from assistant.views import dashboard

# urlpatterns = [
#     path('auth/', auth_page, name='auth'),

#     path(
#         'login/',
#         auth_views.LoginView.as_view(
#             template_name='login_registration.html'
#         ),
#         name='login'
#     ),

#     path('register/', register, name='register'),

#     path(
#         'logout/',
#         auth_views.LogoutView.as_view(next_page='auth'),
#         name='logout'
#     ),

#     path('dashboard/', dashboard, name='dashboard'),
# ]
from django.contrib import admin
from django.urls import path,include
from django.contrib.auth import views as auth_views
from assistant.views import home, dashboard, auth_page, register

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),

    #ai
    path(
        "ai/",
        include("ai_engine.urls")
    ),

    # Home
    path('', home, name='home'),

    # Auth Page
    path('auth/', auth_page, name='auth'),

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
]

# Media files
urlpatterns += static(
    settings.MEDIA_URL,
    document_root=settings.MEDIA_ROOT
)