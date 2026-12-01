from django.http import HttpResponse
from django.urls import path


def home(request):
    return HttpResponse("LabBook töötab!")


urlpatterns = [
    path("", home),
]
