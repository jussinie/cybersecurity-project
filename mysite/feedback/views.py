import logging
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import Http404
from .models import Feedback
from django.db import connection

logger = logging.getLogger(__name__)

@login_required
def home_view(request):
    # Adding the injection flaw: 
    query = request.GET.get("query")
    field = request.GET.get("field")
    print(f'{field}, {query}')
    if field and query is not None:
        #Allow-list is the fix to the flaw
        #if field not in {"title", "content"}:
        #    field = "title"
        sql = (f"SELECT id, title, content FROM feedback_feedback WHERE owner_id = %s AND {field} LIKE %s")
        with connection.cursor() as cursor:
            cursor.execute(sql, [request.user.id, f"%{query}%"])
            rows = cursor.fetchall()
        feedbacks = [{"id": r[0], "title": r[1], "content": r[2]} for r in rows]
    else:
        feedbacks = Feedback.objects.filter(owner=request.user)
    
    context = {'feedbacks': feedbacks}
    return render(request, 'pages/home.html', context)

@login_required
def feedback_view(request, id):
    feedback = get_object_or_404(Feedback, id=id)
    #if feedback.owner != request.user:
    #    logger.warning(f"Attempt to access unauthorized data by: {request.user}")
    #    raise Http404
    return render(request, 'pages/feedback.html', {"feedback": feedback})

def login_view(request):
    if request.method == 'POST':
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            logger.warning("login_failed user=%r", username)

    return render(request, 'pages/login.html')

def logout_view(request):
    logout(request)
    return redirect('/')

