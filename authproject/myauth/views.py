from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # login(request, user)  # Optionally log the user in directly
            return redirect('login')  # or 'login' if you want them to log in first
    else:
        form = UserCreationForm()

    return render(request, 'myauth/signup.html', {'form': form})
