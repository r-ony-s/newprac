from django.urls import path
from . import views

urlpatterns = [
    path('', views.Register, name='register'),
    path('login/', views.user_login, name='login'),
]