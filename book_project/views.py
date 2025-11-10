from http.client import HTTPResponse

from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def salom_beruvchi(request):
    return HttpResponse("Assalomu alekum brat")




