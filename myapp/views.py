from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import *


# Create your views here.

def index(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        ContactMessage.objects.create(name=name, email=email, message=message)

    return render(request, 'index.html')