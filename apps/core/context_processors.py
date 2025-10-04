from .models import SiteSettings
from apps.blog.models import Blog

def site_settings(request):
    settings = SiteSettings.objects.filter(is_active=True).first()
    latest_blogs = Blog.objects.order_by('-created_at')[:3]
    return {
        'site_settings': settings,
        'latest_blogs': latest_blogs,
    }
