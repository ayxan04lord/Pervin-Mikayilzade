from .models import SEOSettings, SiteSettings, Slider
from apps.blog.models import Blog

def site_settings(request):
    """Saytın ümumi ayarları və son bloqlar"""
    return {
        "site_settings": SiteSettings.objects.filter(is_active=True).first(),
        "recent_posts": Blog.objects.order_by("-created_at")[:3],
    }

def seo_settings(request):
    """Səhifə üçün dinamik SEO məlumatları"""
    # URL → SEO page mapping
    paths = {
        '/': 'home',
        '/about/': 'about',
        '/contact/': 'contact',
        '/blog/': 'blog',
        '/appointment/': 'appointment',
        '/services/': 'services',
    }

    current_path = paths.get(request.path, None)

    # Default SEO
    try:
        default_seo = SEOSettings.objects.get(page="default")
    except SEOSettings.DoesNotExist:
        default_seo = None

    # Page-specific SEO
    page_seo = default_seo
    if current_path:
        try:
            page_seo = SEOSettings.objects.get(page=current_path)
        except SEOSettings.DoesNotExist:
            pass

    # SEO dictionary
    return {
        "seo": {
            "title": (page_seo.title if page_seo else None) or (default_seo.title if default_seo else ""),
            "description": (page_seo.description if page_seo else None) or (default_seo.description if default_seo else ""),
            "keywords": (page_seo.keywords if page_seo else None) or (default_seo.keywords if default_seo else ""),
            "og_title": (page_seo.og_title if page_seo else None) or (default_seo.og_title if default_seo else ""),
            "og_description": (page_seo.og_description if page_seo else None) or (default_seo.og_description if default_seo else ""),
            "og_image": (page_seo.og_image if page_seo and page_seo.og_image else None) or (default_seo.og_image if default_seo and default_seo.og_image else None),
            "og_type": (page_seo.og_type if page_seo else None) or (default_seo.og_type if default_seo else "website"),
            "twitter_card": (page_seo.twitter_card if page_seo else None) or (default_seo.twitter_card if default_seo else "summary_large_image"),
            "twitter_site": (page_seo.twitter_site if page_seo else None) or (default_seo.twitter_site if default_seo else ""),
            "twitter_creator": (page_seo.twitter_creator if page_seo else None) or (default_seo.twitter_creator if default_seo else ""),
            "robots_txt": (page_seo.robots_txt if page_seo else None) or (default_seo.robots_txt if default_seo else ""),
            "google_analytics_id": (page_seo.google_analytics_id if page_seo else None) or (default_seo.google_analytics_id if default_seo else ""),
            "google_tag_manager_id": (page_seo.google_tag_manager_id if page_seo else None) or (default_seo.google_tag_manager_id if default_seo else ""),
            "google_search_console_verification": (page_seo.google_search_console_verification if page_seo else None) or (default_seo.google_search_console_verification if default_seo else ""),
        }
    }

def slider_context(request):
    if request.path == "/":
        return {"sliders": []}  # Ana səhifə üçün boş siyahı

    path = request.path.strip("/").split("/")[0]

    # URL → model page mapping
    URL_TO_PAGE = {
        'haqqimizda': 'about',
        'elaqe': 'contact',
        'xidmetler': 'service',
        'bloq': 'blog',
        'qebula-yazil': 'appointment',
    }

    page = URL_TO_PAGE.get(path, path)  # əgər mapping yoxdursa, eyni dəyəri götür
    sliders = Slider.objects.filter(page=page, is_active=True)
    return {"sliders": sliders}