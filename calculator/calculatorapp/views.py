from django.shortcuts import render
from django.http import HttpResponse
def home(request):
    return HttpResponse("hello from Django app.welcome to our calculator app")

# Create your views here.
