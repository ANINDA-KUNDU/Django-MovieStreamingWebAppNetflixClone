from django.db import models
from django.contrib.auth.models import User
from userprofile.models import Profiles

# Create your models here.

class Movie(models.Model):
    AGE_LIMIT = (
        ('Kids', 'KIDS'),
        ('All', 'ALL'),
    )
    TYPE_MOVIE = (
        ('Movie', 'MOVIE'),
        ('Seasonal', 'SEASONAL'),
    )
    created_by = models.ForeignKey(User, on_delete = models.CASCADE)
    title = models.CharField()
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add = True)
    file = models.FileField(upload_to = "movie/")
    image = models.ImageField(upload_to = "image")
    age = models.CharField(choices = AGE_LIMIT, default = "ALL")
    type = models.CharField(choices = TYPE_MOVIE, default = "MOVIE")
        
    def __str__(self):
        return self.title


class Notification(models.Model):
    created_for = models.ForeignKey(Profiles, on_delete = models.CASCADE, related_name = "userprofiles")
    title = models.CharField()
    body = models.CharField(max_length = 255)
    status = models.BooleanField(default = False)
    created_by = models.ForeignKey(User, on_delete = models.CASCADE)
    
    def __str__(self):
        return self.title