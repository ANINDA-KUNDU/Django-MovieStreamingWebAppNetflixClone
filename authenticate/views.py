from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout

# Create your views here.


def signup(request):
    # Pre-fill the signup email from session (set by go_to_signup_page)
    email = request.session.pop('started','')
    
    
    if request.method == "POST":
        first_name = request.POST.get('first_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        user_data_has_error = False
        
        if User.objects.filter(username = username).exists():
            user_data_has_error = True
            messages.error(request, 'This username is already registered.')
        
        if User.objects.filter(email = email).exists():
            user_data_has_error = True
            messages.error(request, 'This email is already taken.')
        
        if len(password)<5:
            user_data_has_error = True
            messages.error(request, 'Password should be minimum of five characters.')
        
        if user_data_has_error == True:
            return redirect('signup')
        
        else:
            user = User.objects.create_user(
                first_name = first_name,
                username = username,
                email = email,
                password = password
            )
            user.save()
            messages.success(request, 'Your account has been created successfully.')
            return redirect('login')
        
    return render(request, 'authenticate/signup.html', {'email': email})


def go_to_signup_page(request):
    if request.method == "POST":
        started = request.POST.get('started')
        request.session['started'] = started
        return redirect('signup')
    else:
        messages.error(request, 'This email is not right')
        return redirect('index')


def LoginView(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username = username, password = password)
        if user is not None:
            login(request, user)
            return redirect('profile_page')
        else:
            messages.error(request, 'Your credentials are not correct.')
            return redirect('login')
    return render(request, 'authenticate/login.html')


def LogoutView(request):
    logout(request)
    return redirect('home')