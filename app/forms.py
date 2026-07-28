from django import forms
from django.contrib.auth.models import User
from app.models import *


# 1. Built-in User model ke liye fields define karein
class UserMF(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password'] 
        help_texts={'username':' '}
        widgets={'password':forms.PasswordInput}


class User_ProfileMF(forms.ModelForm):
    class Meta:
        model = User_Profile
        # fields = ['adress', 'user_Image'] 
        exclude=['username']





