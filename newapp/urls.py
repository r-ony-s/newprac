from django.urls import path
from . import views

urlpatterns = [
    path('', views.Register, name='register'),
    path('login/', views.user_login, name='login'),
    path('profile/', views.Profile, name='profile'),
    path('password-change/', views.UserPassChange, name='password_change'),
]  