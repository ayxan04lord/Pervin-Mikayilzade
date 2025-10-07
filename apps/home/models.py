from django.db import models
from django.core.exceptions import ValidationError

class Slider(models.Model):
    video_url = models.URLField(
        verbose_name="Video linki",
        blank=True, null=True
    )
    title = models.CharField(
        max_length=255,
        verbose_name="Başlıq",
        blank=True, null=True
    )
    description = models.TextField(
        verbose_name="Qısa mətn",
        blank=True, null=True
    )
    background = models.ImageField(upload_to="sliders/", blank=True, null=True)

    class Meta:
        verbose_name = "Slayder"
        verbose_name_plural = "Slayder"

    def clean(self):
        if not self.pk and Slider.objects.exists():
            raise ValidationError("Yalnız bir Slayder ola bilər.")

    def __str__(self):
        return self.title or "Slayder"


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
        verbose_name = "Haqqımızda"
        verbose_name_plural = "Haqqımızda"

    def __str__(self):
        return self.title or "Haqqımızda"


class ServiceSection(models.Model):
    title = models.CharField(
        max_length=255, 
        verbose_name="Başlıq", 
        blank=True, null=True
    )
    description = models.TextField(
        verbose_name="Qısa təsvir", 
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

    def clean(self):
        """ Yalnız bir dəfə əlavə olunsun deyə yoxlama (opsional) """
        if ServiceSection.objects.exists() and not self.pk:
            raise ValidationError("Yalnız bir 'Service Section' əlavə oluna bilər.")

    def __str__(self):
        return self.title or "Xidmətlər Bölməsi"


class Service(models.Model):
    title = models.CharField(
        max_length=255, 
        verbose_name="Başlıq", 
        blank=True, null=True
    )
    description = models.TextField(
        verbose_name="Qısa təsvir", 
        blank=True, null=True
    )
    icon = models.ImageField(
        upload_to='services/icons/', 
        verbose_name="İkon", 
        blank=True, null=True
    )
    link = models.URLField(
        verbose_name="Link", 
        blank=True, null=True
    )

    class Meta:
        verbose_name = "Xidmət"
        verbose_name_plural = "Xidmətlər"

    def __str__(self):
        return self.title or "Xidmət"


class Testimonial(models.Model):
    quote = models.TextField(
        verbose_name="Sitat",
        blank=True, null=True
    )
    founder_name = models.CharField(
        max_length=255,
        verbose_name="Ad",
        blank=True, null=True
    )
    founder_position = models.CharField(
        max_length=255,
        verbose_name="Vəzifə / Təsvir",
        blank=True, null=True
    )
    founder_image = models.ImageField(
        upload_to='testimonial/founders/',
        verbose_name="Founder şəkil",
        blank=True, null=True
    )

    class Meta:
        verbose_name = "Rəy"
        verbose_name_plural = "Rəylər"

    def __str__(self):
        return self.founder_name or "Rəy"

class VideoSection(models.Model):
    video_url = models.URLField(
        verbose_name="Video linki",
        blank=True, null=True
    )
    background_image = models.ImageField(
        upload_to='video/section_bg/',
        verbose_name="Fon şəkil",
        blank=True, null=True
    )

    class Meta:
        verbose_name = "Video Bölməsi"
        verbose_name_plural = "Video Bölməsi"

    def __str__(self):
        return self.video_url or "Video Bölməsi"


