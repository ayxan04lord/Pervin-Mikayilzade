from django.contrib import admin
from django.urls import include, path
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.home.urls')),
    path('haqqimizda/', include('apps.about.urls')),
    path('xidmetler/', include('apps.service.urls')),
    path('bloq/', include('apps.blog.urls')),
    path('elaqe/', include('apps.contact.urls')),
    path('qebula-yazil/', include('apps.appointment.urls'))
]

if settings.DEBUG:  # yalnız development zamanı media faylları göstərilsin
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
