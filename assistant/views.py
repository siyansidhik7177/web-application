from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.decorators import user_passes_test
from .email_service import generate_email
from assistant.models import Resume
from assistant.parser.resume_parser import parse_resume
from assistant.ai.ats_engine import analyze_resume
from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required

from .models import ChatHistory, ChatSession
from .chatbot import get_response

from .models import ChatSession

from .models import Resume
import os


# ==========================
# HOME PAGE
# ==========================
def home(request):
    return render(request, 'home.html')


# ==========================
# LOGIN / REGISTER PAGE
# ==========================
def auth_page(request):
    return render(request, 'login_registration.html')


# ==========================
# REGISTER USER
# ==========================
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

        messages.success(
            request,
            "Account created successfully."
        )

        return redirect('auth')

    return redirect('auth')



# ==========================
# USER DASHBOARD
# ==========================
def dashboard(request):

    # Admin Redirect
    if request.user.is_authenticated and request.user.is_superuser:
        return redirect('admin_dashboard')

    # Default values
    latest_resume = None
    resume_name = None

    # Username to display
    user_name = "Guest User"

    if request.user.is_authenticated:

        user_name = request.user.username

        # Resume Upload
        if request.method == "POST":

            resume_file = request.FILES.get('resume')

            if resume_file:
                Resume.objects.create(
                    user=request.user,
                    resume=resume_file
                )

        # Latest Resume
        latest_resume = Resume.objects.filter(
            user=request.user
        ).last()

        if latest_resume:
            resume_name = os.path.basename(
                latest_resume.resume.name
            )

    return render(
        request,
        'dashboard.html',
        {
            'user_name': user_name,
            'latest_resume': latest_resume,
            'resume_name': resume_name
        }
    )

# ==========================
# ADMIN DASHBOARD
# ==========================
@user_passes_test(lambda u: u.is_superuser)
def admin_dashboard(request):

    total_users = User.objects.count()
    total_resumes = Resume.objects.count()

    recent_users = User.objects.order_by(
        '-date_joined'
    )[:5]

    recent_resumes = Resume.objects.order_by(
        '-uploaded_at'
    )[:10]

    context = {
        'total_users': total_users,
        'total_resumes': total_resumes,
        'recent_users': recent_users,
        'recent_resumes': recent_resumes,
    }

    return render(
        request,
        'admin_dashboard.html',
        context
    )


# ==========================
# DELETE USER
# ==========================
@user_passes_test(lambda u: u.is_superuser)
def delete_user(request, user_id):

    user = User.objects.get(id=user_id)

    if not user.is_superuser:
        user.delete()

    return redirect('admin_dashboard')


###############################
#email generator view
##############################

@login_required
def email_generator(request):

    generated_email = ""

    if request.method == "POST":

        email_type = request.POST.get("email_type")
        applicant_name = request.POST.get("applicant_name")
        company = request.POST.get("company")
        role = request.POST.get("role")
        recruiter = request.POST.get("recruiter")
        notes = request.POST.get("notes")

        generated_email = generate_email(
            email_type,
            applicant_name,
            company,
            role,
            recruiter,
            notes,
        )

    return render(
        request,
        "email_generator.html",
        {
            "generated_email": generated_email
        },
    )
    
    
###########################3
#resume analysis view
###########################3
@login_required
def resume_analysis(request):

    # Get latest uploaded resume
    latest_resume = Resume.objects.filter(
        user=request.user
    ).last()

    if not latest_resume:
        messages.error(request, "Please upload a resume first.")
        return redirect("dashboard")

    # Parse Resume
    parsed = parse_resume(latest_resume.resume.path)

    # AI Analysis
    analysis = analyze_resume(parsed)

    context = {
        "resume": latest_resume,
        "parsed": parsed,
        "analysis": analysis,
    }

    return render(
        request,
        "resume_analysis.html",
        context
    )
    
############################
#chatbot views
############################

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