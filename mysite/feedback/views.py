import logging
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.http import Http404
from .models import Feedback
from django.db import connection
import base64
from django.conf import settings
from cryptography.fernet import Fernet

logger = logging.getLogger(__name__)

@login_required
def home_view(request):

    # Adding the injection flaw: 
    query = request.GET.get("query")
    field = request.GET.get("field")
    print(f'{field}, {query}')
    if field and query is not None:
        #Allow-list is the fix to the flaw 4. Uncomment rows 24-25.
        #if field not in {"title", "content"}:
        #    field = "title"
        sql = (f"SELECT id, title, content FROM feedback_feedback WHERE owner_id = %s AND {field} LIKE %s")
        with connection.cursor() as cursor:
            cursor.execute(sql, [request.user.id, f"%{query}%"])
            rows = cursor.fetchall()
        feedbacks = [{"id": r[0], "title": r[1], "content": r[2]} for r in rows]
    else:
        feedbacks = Feedback.objects.filter(owner=request.user)

    users = User.objects.exclude(id=request.user.id)   
    context = {'feedbacks': feedbacks, 'users': users}

    return render(request, 'pages/home.html', context)

@login_required
def feedback_view(request, id):
    feedback = get_object_or_404(Feedback, id=id)
    #Turn on to fix flaw 1 by removing comment from 43 and 45. For flaw 2, uncomment row 44 and keep row 43 uncommented. 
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
        #Turn on with logging on flaw 2
        #else:
            #logger.warning("login_failed user=%r", username)

    return render(request, 'pages/login.html')

def logout_view(request):
    logout(request)
    return redirect('/')

@login_required
def add_feedback_view(request):
    if request.method == 'POST':
        sender_email = request.user.email
        encoded_email = base64.b64encode(sender_email.encode("utf-8")).decode("utf-8")
        #Fix for flaw 5. Remember to uncomment lines 151-152 in settings.py to enable the dotenv and add encryption.
        #Also uncomment row 80 and comment out row 81 to fix flaw 5.
        #fernet = Fernet(settings.FEEDBACK_ENCRYPTION_KEY.encode("utf-8"))
        #encrypted_email = fernet.encrypt(sender_email.encode("utf-8")).decode("utf-8")
        receiver = request.POST.get('receiver')
        title = request.POST.get('title')
        content = request.POST.get('content')
        recipient = User.objects.filter(id=receiver).first()
        if recipient and title and content:
            #Feedback.objects.create(owner=recipient, title=title, content=content, sender_email=encrypted_email)
            Feedback.objects.create(owner=recipient, title=title, content=content, sender_email=encoded_email)
    return redirect('home')

def decrypt_sender_email(email):
    if not email:
        return ""
    try:
        fernet = Fernet(settings.FEEDBACK_ENCRYPTION_KEY.encode("utf-8"))
        return fernet.decrypt(email.encode("utf-8")).decode("utf-8")
    except Exception:
        return "not able to decrypt"

# Here is the addition to fix flaw 5. 
# Admins are shown all feedback and also the decrypted sender email so they can reach out to the individuals, if needed.
# It doesn't have the injection flaw, as that is demonstrated in the home view. 
# I also did not remove the old emails or the encoded ones, just decrypted the feedback where email was encrypted. Otherwise, an error is raised.
# There is a new user ruth/hr-big-boss that can use the admin view through staff permissions.
# When testing the fix, remember to uncomment rows 151 and 152 from settings.py
@login_required
def hr_view(request):
    if not request.user.is_staff:
        return redirect('home')

    query = request.GET.get("query")
    field = request.GET.get("field")
    print(f'{field}, {query}')
    if field and query is not None:
        if field not in {"title", "content"}:
            field = "title"
        sql = (f"SELECT id, title, content, sender_email FROM feedback_feedback WHERE {field} LIKE %s")
        with connection.cursor() as cursor:
            cursor.execute(sql, [f"%{query}%"])
            rows = cursor.fetchall()
        feedbacks = [{"id": r[0], "title": r[1], "content": r[2], "sender_email": r[3]} for r in rows]
        #feedbacks = [{"id": r[0], "title": r[1], "content": r[2], "sender_email": decrypt_sender_email(r[3])} for r in rows]
    else:
        #feedbacks = [{"id": f.id, "title": f.title, "content": f.content, "sender_email": decrypt_sender_email(f.sender_email)} for f in Feedback.objects.all()]
        feedbacks = Feedback.objects.all()

    users = User.objects.exclude(id=request.user.id)   
    context = {'feedbacks': feedbacks, 'users': users}

    return render(request, 'pages/hr.html', context)