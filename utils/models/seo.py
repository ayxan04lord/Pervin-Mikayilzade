from django.db import models

class SEOModel(models.Model):
    meta_title = models.TextField(verbose_name="Meta Başlıq", null=True, blank=True)
    meta_description = models.TextField(verbose_name="Meta Təsvir", null=True, blank=True)
    meta_keyword = models.TextField(verbose_name="Meta Açar Söz", null=True, blank=True)
    
    class Meta:
        abstract=True
