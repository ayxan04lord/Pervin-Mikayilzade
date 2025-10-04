from django.shortcuts import render
from .models import About
from apps.home.models import  Testimonial, VideoSection

def index(request):
    context = {
        'about': About.objects.first(),
        'testimonials': Testimonial.objects.all(),
        'video_section': VideoSection.objects.first()
    }
    return render(request, 'pages/about/about.html', context)
