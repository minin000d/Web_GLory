from django.contrib import admin
from .models import Services

@admin.register(Services)
class ServicesAdmin(admin.ModelAdmin):
    list_display = ['name', 'day_and_data', 'time', 'procedure', 'phone']
    list_filter = ['created', 'publish']
    search_fields = ['name', 'phone']
    date_hierarchy = 'publish'
    ordering = ['publish']