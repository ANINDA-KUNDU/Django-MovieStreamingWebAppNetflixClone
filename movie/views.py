from django.shortcuts import render, get_object_or_404, redirect
from userprofile.models import Profiles
from movie.models import Movie, Notification
from django.db.models import Q
# Create your views here.


def watch(request, pk):
    profiles = get_object_or_404(Profiles, id=pk)
    movies = Movie.objects.first()
    films = Movie.objects.filter(age = profiles.age)
    notifications = Notification.objects.filter(created_for=profiles)
    return render(request, 'movie/watch.html', {'profiles': profiles, 'movies': movies, 'films': films, 'notifications': notifications})

def movie_detail(request, pk):
    movies = get_object_or_404(Movie, id=pk)
    return render(request, 'movie/movie_detail.html', {'movies': movies})

def play(request, pk):
    play = get_object_or_404(Movie, id=pk)
    return render(request, 'movie/play.html', {'play': play})

def search(request):
    if request.method == 'GET':
        search = request.GET.get('search','')
        movies = Movie.objects.filter(Q(title__icontains=search))
    return render(request, 'movie/search.html',{'movies': movies, 'search': search,})

def notification(request, pk):
    profiles = get_object_or_404(Profiles, id = pk)
    notifications = Notification.objects.filter(created_for = profiles)
    return render(request, 'movie/notification.html', {'notifications': notifications, 'profiles': profiles})

def delete_notification(request, pk):
    notifications = get_object_or_404(Notification, id=pk )
    profile_id = notifications.created_for.id
    notifications.delete()
    return redirect("watch", pk=profile_id)

def update_notification(request, pk):
    notifications = Notification.objects.get(id = pk)
    notifications.status = True
    profile_id = notifications.created_for.id
    notifications.save()
    return redirect('notification', pk=profile_id)