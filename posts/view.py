from django.http import HttpResponse
from django.shortcuts import render, HttpResponseRedirect


def html_view(request):
    return render(request, "base.html")