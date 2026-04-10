from django import forms
from django.contrib.auth.forms import UserCreationForm,UserChangeForm
from django.contrib.auth.models import User


class RegistrationForm(UserCreationForm):
    email=forms.EmailField(widget=forms.EmailInput(attrs={'placeholder':'Enter your email','class':'form-control   '}))

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

class ChangeUserForm(UserChangeForm):
    password=None
    class Meta:
        model = User
        fields = ['username','first_name','last_name','email',]