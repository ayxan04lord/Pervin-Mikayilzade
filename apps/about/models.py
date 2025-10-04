from django.db import models

class About(models.Model):
    title = models.CharField(
        max_length=255, 
        verbose_name="Başlıq", 
        blank=True, null=True
    )
    description = models.TextField(
        verbose_name="Mətn", 
        blank=True, null=True
    )
    image = models.ImageField(
        upload_to='about/', 
        verbose_name="Əsas şəkil", 
        blank=True, null=True
    )
    icon1 = models.ImageField(
        upload_to='about/icons/', 
        verbose_name="İkon 1", 
        blank=True, null=True
    )
    icon2 = models.ImageField(
        upload_to='about/icons/', 
        verbose_name="İkon 2", 
        blank=True, null=True
    )

    class Meta:
        verbose_name = "Haqqımda"
        verbose_name_plural = "Haqqımda"

    def __str__(self):
        return self.title or "Haqqımda"
