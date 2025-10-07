from django.shortcuts import render, get_object_or_404
from .models import Blog
from apps.service.models import Service
from django.core.paginator import Paginator


def index(request):
    blogs = Blog.objects.filter(show_on_home=True).order_by('-created_at')
    paginator = Paginator(blogs, 5)  
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    recent_services = Service.objects.order_by('-created_at')[:7]
    
    context = {
        "page_obj": page_obj,
        "recent_services": recent_services
    }
    return render(request, 'pages/blog/blog.html', context)

def blog_detail(request, pk):
    blog = get_object_or_404(Blog, slug=slug)
    recent_services = Service.objects.order_by('-created_at')[:7]
    
    context = {
        "blog": blog,
        "recent_services": recent_services
    }
    return render(request, 'pages/blog_details/blog_details.html', context)