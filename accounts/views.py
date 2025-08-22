from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate

# Create your views here.
def Login(request):
    if request.method == 'POST':
        name = request.POST['name']
        password = request.POST['password']

        user = authenticate(username = name, password = password)

        if user is not None:
            # login 
            print(user)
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
            newUser = User.objects.create(username = name, email = email, password = password)
            newUser.save()
            messages.success(request, "Registration Successfull")
            return redirect('login')

    return render(request, 'register.html')

def Profile(request):
    return render(request, 'profile.html')

def Settings(request):
    return render(request, 'settings.html')