from django.db import models


class Resource(models.Model):
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=100)
    location = models.CharField(max_length=100, blank=True, default="")

    def __str__(self):
        return self.name
