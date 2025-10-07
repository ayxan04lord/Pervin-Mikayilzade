from django.contrib.sitemaps import Sitemap
from django.shortcuts import reverse
from apps.service.models import Service
from apps.blog.models import Blog

# 1. Statik səhifələr üçün
class StaticViewSitemap(Sitemap):
    priority = 0.8
    changefreq = 'monthly'

    def items(self):
        return [
            'home',
            'about',
            'contact',
            'service',
            'appointment',
            'blog',
        ]

    def location(self, item):
        return reverse(item)


# 2. Xidmətlər (services) üçün
class ServiceSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.7

    def items(self):
        return Service.objects.all()
    
    def location(self, obj):
        return reverse("service_detail", kwargs={"slug": obj.slug})

    def lastmod(self, obj):
        return obj.updated_at if hasattr(obj, 'updated_at') else None


# 3. Blog yazıları üçün
class BlogSitemap(Sitemap):
    changefreq = "daily"
    priority = 0.9

    def items(self):
        return Blog.objects.all()
    
    def location(self, obj):
        return reverse("blog_detail", kwargs={"slug": obj.slug})

    def lastmod(self, obj):
        return obj.updated_at if hasattr(obj, 'updated_at') else None
