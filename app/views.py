from django.shortcuts import render
from app.forms import *

# Create your views here.
from django.core.mail import send_mail
from django.contrib.auth import authenticate,login,logout
from django.http import HttpResponse,HttpResponseRedirect
from django.urls import reverse



# Create your views here.

def home(request):
    return render(request,'home.html')

def user_logout(request):
    logout(request)
    return HttpResponseRedirect(reverse('home'))


def user_login(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']

        AUO=authenticate(username=username,password=password)
        if AUO:
            if AUO.is_active:
                login(request,AUO)
                request.session['username']=username
                return HttpResponseRedirect(reverse('home'))
        else:
            return HttpResponse('Enter correct username or password')
    return render(request,'user_login.html')



def registration(request):
    ESUO=UserMF()
    ESPO=User_ProfileMF()
    d={'ESUO':ESUO,'ESPO':ESPO}
    if request.method=='POST' and request.FILES:
        NMUMFDO=UserMF(request.POST)                     # Non Modifiable user model form data object
        NMPMFDO=User_ProfileMF(request.POST,request.FILES)# Non Modifiable profile model form data object
        if NMUMFDO.is_valid() and NMPMFDO.is_valid():
            MUMFDO=NMUMFDO.save(commit=False)
            password=NMUMFDO.cleaned_data['password']
            MUMFDO.set_password(password)
            MUMFDO.save()
            MPMFDO=NMPMFDO.save(commit=False)
            MPMFDO.username=MUMFDO
            MPMFDO.save()

            send_mail('Registration','Thank you for registring','abhipatil212301@gmail.com',[MUMFDO.email],fail_silently=True)

            return HttpResponse('data save sucessfully')

        return HttpResponse('Invalid data')

    return render(request,'registration.html',d)  