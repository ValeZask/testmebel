from django.contrib import admin
from .models import Furniture, Request

@admin.register(Furniture)
class FurnitureAdmin(admin.ModelAdmin):
    list_display = ['name', 'price']

@admin.register(Request)
class RequestAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone', 'created_at']
    readonly_fields = ['created_at']