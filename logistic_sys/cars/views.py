from django.shortcuts import render
from django.http import HttpResponse


# Create your views here.
def cars_index(request):
    return HttpResponse("Module cars works successfully!")
