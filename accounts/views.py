from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login ,logout
from django.contrib.auth.decorators import login_required

# Create your views here.
def Login(request):
    if request.method == 'POST':
        name = request.POST['name']
        password = request.POST['password']

        user = authenticate(request, username = name, password = password)
        print(user)

        if user is not None:
            login(request, user)
            messages.success(request, "User logged In Successfull!")
            return redirect('home')
        else:
            messages.error(request, "User does'nt Exist!")
            return redirect('login')

    return render(request, 'login.html')

def Register(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        password = request.POST['password']
       
        isAlreadyRegister = User.objects.filter(email = email)
        if isAlreadyRegister:
            messages.error(request, "Email ID already Exists!")
        else:
            newUser = User.objects.create_user(username = name, email = email, password = password)
            newUser.save()
            messages.success(request, "Registration Successfull")
            return redirect('login')

    return render(request, 'register.html')

@login_required(login_url="login")
def Profile(request):
    return render(request, 'profile.html')

@login_required(login_url="login")
def Settings(request):
    return render(request, 'settings.html')

@login_required(login_url="login")
def Logout(request):
    logout(request)
    messages.success(request, "User Log out Successfull!")
    return redirect('login')
