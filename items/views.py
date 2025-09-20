from django.shortcuts import render
from .models import Item

def landing_page(request):
    items = Item.objects.all()
    return render(request, 'items/landing.html', {'items': items})

def about_page(request):
    return render(request, 'items/about.html')

def collections_page(request):
    return render(request, 'items/collections.html')
