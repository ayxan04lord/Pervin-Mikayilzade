from django.db import models
from django.core.validators import MaxLengthValidator
from django.utils.translation import gettext_lazy as _

class Slider(models.Model):
    PAGE_CHOICES = [
        ("default", "Default"),
        ("about", "Haqqımızda"),
        ("contact", "Əlaqə"),
        ("blog", "Bloq"),
        ("appointment", "Müraciət"),
        ("service", "Xidmətlər")
    ]

    page = models.CharField(max_length=50, choices=PAGE_CHOICES)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to="slider/")
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.page} - {self.title}"

class SiteSettings(models.Model):
    """Saytın ümumi ayarları və Footer məlumatları"""
    
    # Əsas sayt məlumatları
    site_name = models.CharField(
        max_length=255,
        verbose_name="Saytın adı",
        null=True,
        blank=True
    )
    logo = models.ImageField(
        upload_to='settings/',
        blank=True,
        null=True,
        verbose_name="Loqo"
    )
    footer_logo = models.ImageField(
        upload_to='settings/',
        blank=True,
        null=True,
        verbose_name="Footer Loqo"
    )
    favicon = models.ImageField(
        upload_to='settings/favicon/',
        blank=True,
        null=True,
        verbose_name="Favicon"
    )
    about_text = models.TextField(
        blank=True,
        null=True,
        verbose_name="Haqqında mətni"
    )
    about_image = models.ImageField(
        upload_to='settings/',
        blank=True,
        null=True,
        verbose_name="Haqqında şəkli"
    )

    # Əlaqə məlumatları
    address = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        verbose_name="Ünvan"
    )
    google_map_link = models.TextField(
        blank=True,
        null=True,
        verbose_name="Google Map Linki"
    )
    google_map_iframe_link = models.TextField(
        blank=True,
        null=True,
        verbose_name="Google Map İframe Linki"
    )
    email = models.EmailField(
        blank=True,
        null=True,
        verbose_name="Email"
    )
    phone = models.CharField(
        max_length=50,
        blank=True,
        null=True,
        verbose_name="Telefon"
    )

    # Sosial şəbəkələr
    facebook = models.URLField(
        blank=True,
        null=True,
        verbose_name="Facebook linki"
    )
    instagram = models.URLField(
        blank=True,
        null=True,
        verbose_name="Instagram linki"
    )
    youtube = models.URLField(
        blank=True,
        null=True,
        verbose_name="YouTube linki"
    )

    timezone = models.CharField(
        max_length=50,
        default='Asia/Baku',
        verbose_name="Saat qurşağı",
        null=True,
        blank=True
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name="Sayt aktivdir?"
    )

    # Digər məlumatlar
    founding_date = models.DateField(
        blank=True,
        null=True,
        verbose_name="Təşkilatın quruluş tarixi"
    )
    founder = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        verbose_name="Təşkilatın qurucusu"
    )
    description = models.TextField(
        blank=True,
        null=True,
        verbose_name="Təşkilat haqqında qısa təsvir"
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Yaradılma tarixi",
        null=True
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Yenilənmə tarixi",
        null=True
    )

    class Meta:
        verbose_name = "Sayt Ayarı"
        verbose_name_plural = "Sayt Ayarları"

    def __str__(self):
        return "Sayt Ayarları"



class SEOSettings(models.Model):
    """SEO tənzimləmələri üçün model"""
    
    PAGE_CHOICES = [
        ("default", "Default"),
        ("home", "Ana səhifə"),
        ("about", "Haqqımızda"),
        ("contact", "Əlaqə"),
        ("blog", "Bloq"),
        ("appointment", "Müraciət"),
        ("service", "Xidmətlər")
    ]
    
    OG_TYPE_CHOICES = [
        ("website", "Website"),
        ("article", "Article"),
        ("product", "Product"),
    ]
    
    TWITTER_CARD_CHOICES = [
        ("summary", "Summary"),
        ("summary_large_image", "Summary Large Image"),
        ("app", "App"),
        ("player", "Player"),
    ]

    # Səhifə seçimi
    page = models.CharField(
        max_length=255, 
        verbose_name="Səhifə",
        choices=PAGE_CHOICES,
        null=True,
        blank=True
    )

    # Meta etiketlər
    title = models.CharField(
        max_length=60, 
        verbose_name="SEO Başlıq (Title)",
        validators=[MaxLengthValidator(60)],
        help_text="SEO üçün optimal uzunluq 50-60 simvoldur"
    )
    description = models.TextField(
        verbose_name="SEO Təsviri (Description)", 
        blank=True, 
        null=True,
        validators=[MaxLengthValidator(160)],
        help_text="SEO üçün optimal uzunluq 150-160 simvoldur"
    )
    keywords = models.TextField(
        verbose_name="Açar sözlər (Keywords)",
        blank=True, 
        null=True,
        help_text="Vergüllə ayrılmış açar sözlər (məs: python, django, web)"
    )
    
    # Open Graph məlumatları
    og_title = models.CharField(
        max_length=95,
        verbose_name="Open Graph Başlıq (Title)",
        blank=True, 
        null=True,
        help_text="Sosial mediada paylaşılanda görünəcək title"
    )
    og_description = models.TextField(
        verbose_name="Open Graph Təsviri (Description)",
        blank=True, 
        null=True,
        validators=[MaxLengthValidator(300)],
        help_text="Sosial mediada paylaşılanda görünəcək təsvir"
    )
    og_image = models.ImageField(
        upload_to="seo/og/", 
        verbose_name="Open Graph Şəkli", 
        blank=True, 
        null=True,
        help_text="Optimal ölçü: 1200x630 piksel"
    )
    og_type = models.CharField(
        max_length=50,
        verbose_name="Open Graph Növü (Type)",
        default="website",
        choices=OG_TYPE_CHOICES,
        blank=True,
        null=True
    )
    
    # Twitter Card məlumatları
    twitter_card = models.CharField(
        max_length=50, 
        verbose_name="Twitter Card Növü (Type)",
        choices=TWITTER_CARD_CHOICES,
        default="summary_large_image",
        blank=True, 
        null=True
    )
    twitter_site = models.CharField(
        max_length=255,
        verbose_name="Twitter Sayt Handle",
        blank=True, 
        null=True,
        help_text="Twitter hesabınız (məs: @mycompany)"
    )
    twitter_creator = models.CharField(
        max_length=255,
        verbose_name="Twitter Yaradıcısı Handle",
        blank=True, 
        null=True,
        help_text="Məzmun yaradıcısının Twitter hesabı"
    )
    
    # Texniki SEO parametrləri
    robots_txt = models.TextField(
        verbose_name="Robots.txt Məzmunu",
        blank=True, 
        null=True,
        help_text="Robots.txt faylının məzmunu"
    )
    google_analytics_id = models.CharField(
        max_length=20,
        verbose_name="Google Analytics İzləmə ID",
        blank=True, 
        null=True,
        help_text="Google Analytics İzləmə ID (məs: GA_MEASUREMENT_ID)"
    )
    google_tag_manager_id = models.CharField(
        max_length=20,
        verbose_name="Google Tag Manager İD",
        blank=True, 
        null=True,
        help_text="Google Tag Manager Container ID (məs: GTM-XXXXXXX)"
    )
    google_search_console_verification = models.CharField(
        max_length=100,
        verbose_name="Google Search Console Doğrulama Kodu",
        blank=True, 
        null=True,
        help_text="Google Search Console doğrulama meta etiketi məzmunu"
    )
    
    # SEO parametrləri
    enable_canonical_urls = models.BooleanField(
        default=True,
        verbose_name="Canonical URL-ləri Aktivləşdir"
    )
    enable_sitemap = models.BooleanField(
        default=True,
        verbose_name="Sitemap Generasiyası"
    )
    
    # Sistem məlumatları
    is_active = models.BooleanField(
        default=True, 
        verbose_name="Aktivdir?"
    )
    created_at = models.DateTimeField(
        auto_now_add=True, 
        verbose_name="Yaradılma tarixi"
    )
    updated_at = models.DateTimeField(
        auto_now=True, 
        verbose_name="Yenilənmə tarixi"
    )

    class Meta:
        verbose_name = "SEO Tənzimləməsi"
        verbose_name_plural = "SEO Tənzimləmələri"

    def __str__(self):
        return f"SEO - {self.get_page_display() if self.page else 'Default'}"
    
    def save(self, *args, **kwargs):
        """Open Graph məlumatlarını avtomatik doldur"""
        if not self.og_title:
            self.og_title = self.title
        if not self.og_description:
            self.og_description = self.description
        super().save(*args, **kwargs)
