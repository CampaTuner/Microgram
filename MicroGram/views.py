from django.shortcuts import render, redirect
from posts.models import Post, Comment, Like
from django.contrib.auth.models import User
from django.contrib import messages


def Home(request):

    posts = Post.objects.all().order_by('-id')
    users = User.objects.all().order_by('-id')[:5]
    data = {'posts': posts, 'users': users}

    if request.method == 'POST'and request.POST['post_btn'] is not None :
        title = request.POST['title']
        description = request.POST['description']

        if (len(title) > 0 or len(description) > 0 ):
        # HW. import POst Model and create One Post

            image = None
            if 'image' in request.FILES:
                image = request.FILES['image']
                try:
                    Post.objects.create(
                        user = request.user,
                        title=title,
                        description = description,
                        image = image
                    )
                    messages.success(request, "Post Upload Successfully")
                    return redirect('home')
                except Exception as error:
                    print(error)
                    messages.error(request, "Unknown Error Occured!")
                    return redirect('home')
            else:
                messages.error(request, "Post Image is Required!")
                return redirect('home')
        else:
            messages.error(request, "All fields are Required!")
            return redirect('home')
       
    return render(request, 'home.html', data)

def Posts(request):
    posts = Post.objects.all().order_by('id')
    data = {'posts': posts}
    return render(request, 'posts.html', data)
def Saved(request):
    return render(request, 'saved.html')