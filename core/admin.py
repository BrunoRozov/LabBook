from django.contrib import admin

from .models import Resource


@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "category", "location")
    list_filter = ("category",)
    search_fields = ("name", "category", "location")
