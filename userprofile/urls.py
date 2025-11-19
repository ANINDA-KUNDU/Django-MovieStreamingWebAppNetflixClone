from django.urls import path
from . import views

urlpatterns = [
    path('profile-page', views.profile_page, name = "profile_page"),
    path('create-profile', views.create_profile, name = "create_profile"),
    path('manage-profiles', views.manage_profiles, name = "manage_profiles"),
    path('update-profile/<int:pk>', views.update_profile, name = "update_profile"),
    path('delete-profile/<int:pk>', views.delete_profile, name = "delete_profile"),
]

   