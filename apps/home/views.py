from django.shortcuts import render
from .models import Slider, About, ServiceSection, Service, Testimonial, VideoSection, Blog

def index(request):
    context = {
        'slider': Slider.objects.first(), 
        'about': About.objects.first(),    
        'service_section': ServiceSection.objects.first(),
        'services': Service.objects.all().order_by('-id')[:3],
        'testimonials': Testimonial.objects.all(),
        'video_section': VideoSection.objects.first(),
        'blogs': Blog.objects.all()[:3],
    }
    return render(request, 'pages/home/index.html', context)
