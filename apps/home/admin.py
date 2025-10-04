from django.contrib import admin
from .models import Slider, About, ServiceSection, Service, Testimonial, VideoSection, Blog

# ---------------- Slider ----------------
@admin.register(Slider)
class SliderAdmin(admin.ModelAdmin):
    list_display = ('title', 'description', 'video_url', 'background')
    search_fields = ('title', 'description')
    fieldsets = (
        (None, {
            'fields': ('title', 'description', 'video_url', 'background')
        }),
    )

    def has_add_permission(self, request):
        if Slider.objects.exists():
            return False
        return super().has_add_permission(request)

# ---------------- About ----------------
@admin.register(About)
class AboutAdmin(admin.ModelAdmin):
    list_display = ('title',)
    search_fields = ('title', 'description')
    fieldsets = (
        (None, {
            'fields': ('title', 'description', 'image', 'icon1', 'icon2')
        }),
    )

# ---------------- ServiceSection ----------------
@admin.register(ServiceSection)
class ServiceSectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'description')
    search_fields = ('title', 'description')
    fieldsets = (
        (None, {
            'fields': ('title', 'description', 'background_image')
        }),
    )

    def has_add_permission(self, request):
        if ServiceSection.objects.exists():
            return False
        return super().has_add_permission(request)

# ---------------- Service ----------------
@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'description', 'link')
    search_fields = ('title', 'description')
    list_filter = ('title',)
    fieldsets = (
        (None, {
            'fields': ('title', 'description', 'icon', 'link')
        }),
    )

# ---------------- Testimonial ----------------
@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('founder_name', 'founder_position')
    search_fields = ('founder_name', 'founder_position', 'quote')
    fieldsets = (
        (None, {
            'fields': ('quote', 'founder_name', 'founder_position', 'founder_image')
        }),
    )

# ---------------- VideoSection ----------------
@admin.register(VideoSection)
class VideoSectionAdmin(admin.ModelAdmin):
    list_display = ('video_url',)
    fieldsets = (
        (None, {
            'fields': ('video_url', 'background_image')
        }),
    )

# ---------------- Blog ----------------
@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    search_fields = ('title', 'description')
    list_filter = ('created_at',)
    fieldsets = (
        (None, {
            'fields': ('title', 'description', 'image', 'link')
        }),
    )
