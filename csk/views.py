from django.shortcuts import render
from django.http import HttpResponse

def captain(request):
    return HttpResponse("<h1>MSD</h1>")

def vicecaptain(request):
    return HttpResponse("Vice Caption")
