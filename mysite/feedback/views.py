from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Feedback


@login_required
def home_view(request):
    feedbacks = Feedback.objects.filter(owner=request.user)
    context = {'feedbacks': feedbacks}
    return render(request, 'pages/home.html', context)

def login_view(request):
    if request.method == 'POST':
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            print("error!")

    return render(request, 'pages/login.html')

def logout_view(request):
    logout(request)
    return redirect('/')

