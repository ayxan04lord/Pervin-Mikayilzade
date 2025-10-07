from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='blog'),       # bütün bloqlar
    path('<slug:slug>/', views.blog_detail, name='blog_detail'),  # hər bloq üçün detallı səhifə
]
