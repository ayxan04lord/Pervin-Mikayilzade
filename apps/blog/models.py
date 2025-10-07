from django.db import models
from utils.models.seo import SEOModel

class Blog(SEOModel):
    title = models.CharField(max_length=255, verbose_name="Başlıq")
    content = models.TextField(verbose_name="Mətn")
    image = models.ImageField(upload_to="blog/", verbose_name="Şəkil", blank=True, null=True)
    category = models.CharField(max_length=100, verbose_name="Kateqoriya", blank=True, null=True)
    show_on_home = models.BooleanField(
        default=False,
        verbose_name="Ana səhifədə görünsün"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaradılma tarixi")
    slug = models.SlugField(max_length=255, unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)
        
    class Meta:
        verbose_name = "Bloq"
        verbose_name_plural = "Bloqlar"

    def __str__(self):
        return self.title


class BlogComment(models.Model):
    blog = models.ForeignKey(Blog, on_delete=models.CASCADE, related_name="comments")
    name = models.CharField(max_length=100, verbose_name="Ad")
    comment = models.TextField(verbose_name="Şərh")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Şərh"
        verbose_name_plural = "Şərhlər"

    def __str__(self):
        return f"{self.name} - {self.blog.title}"
