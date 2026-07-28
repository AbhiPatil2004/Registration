from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class User_Profile(models.Model):
    username=models.OneToOneField(User,on_delete=models.CASCADE)
    adress=models.TextField()
    user_Image=models.ImageField()
