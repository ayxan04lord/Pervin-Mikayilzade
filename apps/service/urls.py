from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='service'),
    path('<slug:slug>/', views.service_detail, name='service_detail'),  # hər bloq üçün detallı səhifə
]