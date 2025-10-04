from django.contrib import admin
from .models import SiteSettings, SEOSettings

@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ("site_name", "email", "phone", "is_active")
    

@admin.register(SEOSettings)
class SEOSettingsAdmin(admin.ModelAdmin):
    list_display = ("page", "title", "is_active")
    list_filter = ("page", "is_active")
