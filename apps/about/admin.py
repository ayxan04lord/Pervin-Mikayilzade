from django.contrib import admin
from .models import About
@admin.register(About)
class AboutAdmin(admin.ModelAdmin):
    list_display = ('title',)
    search_fields = ('title', 'description')
    fieldsets = (
        (None, {
            'fields': ('title', 'description', 'image', 'icon1', 'icon2')
        }),
    )