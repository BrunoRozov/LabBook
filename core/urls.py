from django.urls import path

from .views import home, resources


urlpatterns = [
    path("", home, name="home"),
    path("catalog/", resources, name="resources_catalog"),
    path("resources/", resources, name="resources"),
]
