# from django.contrib import admin
# from .models import Item

# admin.site.register(Item)

from django.utils.html import format_html


from django.contrib import admin
from .models import Item

@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'price')
