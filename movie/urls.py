from django.urls import path
from . import views

urlpatterns = [
    path('watch/<int:pk>', views.watch, name = "watch"),
    path('movie-detail/<int:pk>', views.movie_detail, name = "movie_detail"),
    path('play/<int:pk>', views.play, name = "play"),
    path('search', views.search, name = "search"),
    path('notification/<int:pk>', views.notification, name = "notification"),
    path('delete-notification/<int:pk>', views.delete_notification, name = "delete_notification"),
    path('update-notification/<int:pk>', views.update_notification, name = "update_notification"),
]