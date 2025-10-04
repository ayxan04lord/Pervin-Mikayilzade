from django.db import models
class Blog(models.Model):
    title = models.CharField(max_length=255, verbose_name="Başlıq")
    content = models.TextField(verbose_name="Mətn")
    image = models.ImageField(upload_to="blog/", verbose_name="Şəkil", blank=True, null=True)
    category = models.CharField(max_length=100, verbose_name="Kateqoriya", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaradılma tarixi")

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
