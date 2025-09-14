from django.http import HttpResponse
from django.shortcuts import render, HttpResponseRedirect

def test_viev(request):
    return HttpResponse("Test view is working")

