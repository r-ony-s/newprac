from django.shortcuts import redirect, render
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from . import forms
from .forms import RegistrationForm
from django.contrib.auth.forms import AuthenticationForm,PasswordChangeForm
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
@login_required(login_url='/login/')
def Profile(request):
    if request.method == 'POST':
        profile_form = forms.ChangeUserForm(request.POST, instance=request.user)
        if profile_form.is_valid():
            profile_form.save()
            messages.success(request, 'Profile updated successfully.')
            return redirect('profile')
    else:
        profile_form = forms.ChangeUserForm(instance=request.user)
    return render(request, 'profile.html', {'form': profile_form})
             # Or redirect to login page
         
def UserPassChange(request):
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            form.save()
            update_session_auth_hash(request, form.user)
            messages.success(request, 'Password changed successfully.')
            return redirect('profile')
    else:
        form = PasswordChangeForm(request.user)
    return render(request, 'update_pass.html', {'form': form})

             # Or redirect to login page
         
    