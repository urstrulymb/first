from django.shortcuts import render
from django.http import HttpResponse

def captain(request):
    return HttpResponse("Hardik")

def vicecaptain(request):
    return HttpResponse("Vice Captain🏏🏏")
