from django.shortcuts import render



def Home(request):
    return render(request, 'home.html')
def Posts(request):
    return render(request, 'posts.html')
def Saved(request):
    return render(request, 'saved.html')