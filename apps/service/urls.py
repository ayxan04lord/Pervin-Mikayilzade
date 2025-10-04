from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='service'),
    path('<int:pk>/', views.service_detail, name='service_detail'),  # hər bloq üçün detallı səhifə
]