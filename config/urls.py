from django.contrib import admin
from django.urls import include, path
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView
from django.contrib.sitemaps.views import sitemap
from config.sitemaps import StaticViewSitemap, ServiceSitemap, BlogSitemap

sitemaps = {
    'static': StaticViewSitemap,
    'services': ServiceSitemap,
    'blog': BlogSitemap,
}

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.home.urls')),
    path('haqqimizda/', include('apps.about.urls')),
    path('xidmetler/', include('apps.service.urls')),
    path('bloq/', include('apps.blog.urls')),
    path('elaqe/', include('apps.contact.urls')),
    path('qebula-yazil/', include('apps.appointment.urls')),
    path('robots.txt', TemplateView.as_view(template_name="robots.txt", content_type="text/plain")),
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='sitemap')
]


if settings.DEBUG:  # yalnız development zamanı media faylları göstərilsin
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
