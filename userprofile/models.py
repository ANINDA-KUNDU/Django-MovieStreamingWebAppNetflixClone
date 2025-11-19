from django.db import models
from django.contrib.auth.models import User

# Create your models here.

    
class Profiles(models.Model):
    AGE_LIMIT = (
        ('Kids', 'KIDS'),
        ('All', 'ALL')
    )
    created_by = models.ForeignKey(User, on_delete = models.CASCADE)
    name = models.CharField()
    age = models.CharField(choices = AGE_LIMIT, default = "ALL")
    
    def __str__(self):
        return self.name
    