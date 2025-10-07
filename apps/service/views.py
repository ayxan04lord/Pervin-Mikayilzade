from django.shortcuts import render, get_object_or_404
from apps.home.models import Testimonial, VideoSection
from .models import ServiceSection, Service
from django.core.paginator import Paginator
from apps.blog.models import Blog

def index(request):
    services = Service.objects.all()
    paginator = Paginator(services, 6)  
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'testimonials': Testimonial.objects.all(),
        'video_section': VideoSection.objects.first(),
        'service_section': ServiceSection.objects.first(),
        'page_obj': page_obj  
    }
    return render(request, 'pages/service/service.html', context)

 # Bloqların modeli

def service_detail(request, pk):
    service = get_object_or_404(Service, slug=slug)
    recent_blogs = Blog.objects.order_by('-created_at')[:7]  # Son 7 bloq

    context = {
        'service': service,
        'recent_blogs': recent_blogs
    }
    return render(request, 'pages/service_details/service_details.html', context)
