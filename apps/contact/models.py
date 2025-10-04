from django.db import models

class ContactMessage(models.Model):
    name = models.CharField(max_length=255, verbose_name="Ad")
    email = models.EmailField(verbose_name="Email")
    message = models.TextField(verbose_name="Mesaj")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Göndərilmə tarixi")

    def __str__(self):
        return f"{self.name} - {self.email}"
    
    class Meta:
        verbose_name = "Əlaqə mesajı"
        verbose_name_plural = "Əlaqə mesajları"

