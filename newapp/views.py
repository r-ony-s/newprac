from django.shortcuts import redirect, render

from .forms import RegistrationForm

# Create your views here.

def Register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save(commit=False)
            print(form.cleaned_data)
            return redirect('register')
             # Or redirect to login page
         
    else:
        form = RegistrationForm()
    return render(request, 'register.html', {'form': form})