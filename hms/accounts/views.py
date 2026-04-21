from django.http import JsonResponse
from django.contrib.auth import authenticate, login
from django.views.decorators.csrf import csrf_exempt
from .models import User
import json
import requests  # ← ADD THIS

EMAIL_SERVICE_URL = "http://127.0.0.1:4000/send-email"  # ← Flask email service

def send_email(action, email, username, extra={}):
    try:
        payload = {"action": action, "email": email, "username": username, **extra}
        requests.post(EMAIL_SERVICE_URL, json=payload, timeout=5)
    except Exception as e:
        print(f"Email error: {e}")  # don't crash if email fails

# 🔹 SIGNUP
@csrf_exempt
def signup(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        email = request.POST.get("email")
        role = request.POST.get("role", "patient")

        if not username or not password or not email:
            return JsonResponse({"error": "All fields required"}, status=400)

        if User.objects.filter(username=username).exists():
            return JsonResponse({"error": "User already exists"}, status=400)

        User.objects.create_user(
            username=username,
            password=password,
            email=email,
            role=role
        )

        # ✅ Send welcome email
        send_email("SIGNUP_WELCOME", email, username)

        return JsonResponse({"message": "User created successfully"})

    return JsonResponse({"error": "Invalid request"}, status=400)


# 🔹 LOGIN
@csrf_exempt
def user_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            if not request.session.session_key:
                request.session.create()

            return JsonResponse({
                "message": "Login successful",
                "username": user.username,
                "role": user.role
            })

        return JsonResponse({"error": "Invalid credentials"}, status=401)

    return JsonResponse({"error": "Invalid request"}, status=400)


# 🔹 CURRENT USER
def current_user(request):
    if request.user.is_authenticated:
        return JsonResponse({
            "username": request.user.username,
            "email": request.user.email,
            "role": request.user.role,
        })

    return JsonResponse({"error": "Not authenticated"}, status=401)