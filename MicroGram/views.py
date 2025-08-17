from django.shortcuts import render

def Home(request):
    return render(request, 'home.html')

def Login(request):
    return render(request, 'login.html')

def Register(request):
    return render(request, 'register.html')

def Profile(request):
    return render(request, 'profile.html')
def Posts(request):
    return render(request, 'posts.html')
def Saved(request):
    return render(request, 'saved.html')
def Settings(request):
    return render(request, 'settings.html')