# from django.shortcuts import render, redirect
# from django.contrib.auth.models import User
# from django.contrib import messages
# from django.contrib.auth.decorators import login_required

# def home(request):
#     return render(request, 'home.html')

# @login_required
# def dashboard(request):
#     return render(request, 'dashboard.html')
# from .models import Resume

# def dashboard(request):

#     if request.method == "POST":
#         resume_file = request.FILES.get('resume')

#         if resume_file:
#             Resume.objects.create(
#                 user=request.user,
#                 resume=resume_file
#             )

#     return render(request, 'dashboard.html')


# def auth_page(request):
#     return render(request, 'login_registration.html')


# def register(request):
#     if request.method == "POST":
#         username = request.POST.get("username")
#         email = request.POST.get("email")
#         password = request.POST.get("password")
#         confirm_password = request.POST.get("confirm_password")

#         if password != confirm_password:
#             messages.error(request, "Passwords do not match.")
#             return redirect('auth')

#         if User.objects.filter(username=username).exists():
#             messages.error(request, "Username already exists.")
#             return redirect('auth')

#         User.objects.create_user(
#             username=username,
#             email=email,
#             password=password
#         )

#         messages.success(request, "Account created successfully.")
#         return redirect('auth')

#     return redirect('auth')
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Resume
import os

def home(request):
    return render(request, 'home.html')





@login_required
def dashboard(request):

    if request.method == "POST":
        resume_file = request.FILES.get('resume')

        if resume_file:
            Resume.objects.create(
                user=request.user,
                resume=resume_file
            )

    latest_resume = Resume.objects.filter(
        user=request.user
    ).last()

    resume_name = None

    if latest_resume:
        resume_name = os.path.basename(
            latest_resume.resume.name
        )

    return render(
        request,
        'dashboard.html',
        {
            'latest_resume': latest_resume,
            'resume_name': resume_name
        }
    )
def auth_page(request):
    return render(request, 'login_registration.html')


def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect('auth')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect('auth')

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, "Account created successfully.")
        return redirect('auth')

    return redirect('auth')