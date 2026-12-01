from django.http import HttpResponse
from django.shortcuts import render

from .models import Resource


def home(request):
    return HttpResponse("LabBook töötab!")


def resources(request):
    resources = Resource.objects.all()
    return render(request, "catalog/resources.html", {"resources": resources})

