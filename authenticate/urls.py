from django.urls import path
from . import views

urlpatterns = [
    path('signup', views.signup, name = "signup"),
    path('login', views.LoginView, name = "login"),
    path('got-to-signup', views.go_to_signup_page, name = "go_to_signup"),
    path('logout', views.LogoutView, name = "logout"),
]