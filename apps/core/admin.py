from django.contrib import admin
from .models import SiteSettings, SEOSettings, Slider

@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ("site_name", "email", "phone", "is_active")
    

@admin.register(SEOSettings)
class SEOSettingsAdmin(admin.ModelAdmin):
    list_display = ("page", "title", "is_active")
    list_filter = ("page", "is_active")

@admin.register(Slider)
class SliderAdmin(admin.ModelAdmin):
    list_display = ('title', 'page', 'is_active', 'order', 'image_preview')
    list_filter = ('page', 'is_active')
    search_fields = ('title', 'description')
    ordering = ('page', 'order')
    list_editable = ('is_active', 'order')
    
    readonly_fields = ('image_preview',)

    fieldsets = (
        (None, {
            'fields': ('page', 'title', 'description', 'image', 'image_preview', 'is_active', 'order')
        }),
    )

    def image_preview(self, obj):
        if obj.image:
            return f'<img src="{obj.image.url}" style="height: 100px;" />'
        return "-"
    image_preview.allow_tags = True
    image_preview.short_description = "Şəkil Önizləmə"