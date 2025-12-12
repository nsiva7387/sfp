from django.shortcuts import render, redirect
from .models import contact, signup


def home(request):
    message_status = "" 
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        new_contact =contact(name=name, email=email, message=message)
        new_contact.save()
        message_status = "sent"  # flag for JS

    return render(request, 'index.html', {"message_status": message_status})

def login_page(request):
    return render(request, 'login.html')


def signup_page(request):
    
    message_status = ""
    if request.method == "POST":
        fullname = request.POST.get('fullname')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get("password")
        confirmpassword = request.POST.get("confrimpassword")

        if password != confirmpassword:
            message_status = "Passwords do not match!"
        elif signup.objects.filter(email=email).exists():
            message_status = "Email already registered!"
        elif signup.objects.filter(username=username).exists():
            message_status = "Username already taken!"
        else:
            new_signup = signup(
                fullname=fullname,
                username=username,
                email=email,
                password=password
            )
            new_signup.save()
            message_status = "Signup successful!"
            return redirect('courses')

    return render(request, 'sinup.html', {"message_status": message_status})
    


def course_page(request):
    return render(request, 'courses.html')

def request_signup(request):
    return render(request, 'requestsinup.html')
