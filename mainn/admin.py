from django.contrib import admin

# Register your models here.

from .models import Coffee

@admin.register(Coffee)
class CoffeeAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "is_featured")
    list_filter = ("is_featured",)
    search_fields = ("name",)
