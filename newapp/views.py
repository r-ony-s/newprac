from django.shortcuts import redirect, render
from django.contrib import messages
from .forms import RegistrationForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import authenticate, login

# Create your views here.

def Register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Registration successful. You can now log in.')
            print(form.cleaned_data)
            return redirect('register')
             # Or redirect to login page
         
    else:
        form = RegistrationForm()
        messages.warning(request, 'Please fill in all fields.')
    return render(request, 'register.html', {'form': form,'type':'register'})



def user_login(request):
    if request.method == 'POST':
        form= AuthenticationForm(request, request.POST)
        if form.is_valid():
            username=form.cleaned_data['username']
            pass_word=form.cleaned_data['password']
            user=authenticate(username=username, password=pass_word)
            if user is not None:
                login(request, user)
                messages.success(request, 'Login successful.')
                return redirect('register')
    else:
        form=AuthenticationForm()
    return render(request, 'register.html', {'form': form,'type':'login'})