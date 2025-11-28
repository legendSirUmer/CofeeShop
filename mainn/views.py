from django.shortcuts import render

# Create your views here.

from .models import Coffee

def index(request):
    coffees = Coffee.objects.filter(is_featured=True)
    return render(request, "index.html", {"coffees": coffees})