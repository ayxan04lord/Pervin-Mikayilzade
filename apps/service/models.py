from django.db import models
from utils.models.seo import SEOModel
from django.utils.text import slugify


# Service Section (bölmə başlığı, təsviri, fon)
class ServiceSection(models.Model):
    title = models.CharField(
        max_length=255,
        verbose_name="Bölmə başlığı",
        blank=True, null=True
    )
    description = models.TextField(
        verbose_name="Bölmə təsviri",
        blank=True, null=True
    )
    background_image = models.ImageField(
        upload_to='services/section_bg/',
        verbose_name="Fon şəkil",
        blank=True, null=True
    )
    

    class Meta:
        verbose_name = "Xidmətlər Bölməsi"
        verbose_name_plural = "Xidmətlər Bölməsi"

    def __str__(self):
        return self.title or "Xidmətlər Bölməsi"


# Service (hər bir xidmət)
class Service(SEOModel):
    title = models.CharField(
        max_length=255, 
        verbose_name="Başlıq", 
        blank=True, null=True
    )
    description = models.TextField(
        verbose_name="Təsvir", 
        blank=True, null=True
    )
    icon = models.ImageField(
        upload_to='services/icons/', 
        verbose_name="İkon", 
        blank=True, null=True
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True, 
        verbose_name="Yaradılma tarixi"
    )
    slug = models.SlugField(max_length=255, unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = "Xidmət"
        verbose_name_plural = "Xidmətlər"
        ordering = ['created_at']

    def __str__(self):
        return self.title or "Xidmət"
