from django.urls import path

from .views import home_view, login_view, logout_view, feedback_view, add_feedback_view, hr_view

urlpatterns = [
    path('', login_view, name='login'),
    path('home', home_view, name='home'),
    path('hr', hr_view, name='hr'),
    path('add_feedback/', add_feedback_view, name='add_feedback'),
    path('feedback/<int:id>', feedback_view, name='feedback'),
    path('logout/', logout_view, name='logout')
]
