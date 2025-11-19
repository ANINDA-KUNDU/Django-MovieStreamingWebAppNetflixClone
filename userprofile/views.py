from django.shortcuts import render,redirect
from userprofile.models import Profiles
from django.contrib import messages
# Create your views here.

def profile_page(request):
    profiles = Profiles.objects.filter(created_by = request.user)
    return render(request, 'userprofile/profile_page.html',{'profiles': profiles})

def create_profile(request):
    if request.method == "POST":
        add_profile = request.POST.get('add_profile')
        age_type = request.POST.get('age_type')
        Profiles.objects.create(
            created_by = request.user,
            name = add_profile,
            age = age_type,
        )
        messages.success(request, 'You have successfully created profile')
        return redirect('profile_page')
    return render(request, 'userprofile/create_profile.html')


def manage_profiles(request):
    profiles = Profiles.objects.filter(created_by = request.user)
    return render(request, 'userprofile/manage_profiles.html',{'profiles': profiles})

def update_profile(request, pk):
    profiles = Profiles.objects.filter(created_by = request.user).get(id=pk)
    if request.method == "POST":
        update_profile = request.POST.get('update_profile')
        age_type = request.POST.get('age_type')
        profiles.name = update_profile
        profiles.age = age_type
        profiles.save()
        messages.success(request, ' Congratulation! Your profile has been updated successfully.')
        return redirect('manage_profiles')
    return render(request, 'userprofile/update_profile.html',{'profiles': profiles})


def delete_profile(request, pk):
    profiles = Profiles.objects.filter(created_by = request.user).get(id=pk)
    profiles.delete()
    messages.success(request, 'Success! Your profile has been deleted successfully.')
    return redirect('manage_profiles')