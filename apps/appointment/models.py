from django.db import models

class Appointment(models.Model):
    name = models.CharField(max_length=100, verbose_name="Ad")
    surname = models.CharField(max_length=100, verbose_name="Soyad")
    phone = models.CharField(max_length=20, verbose_name="Telefon nömrəsi")
    email = models.EmailField(verbose_name="E-poçt")
    message = models.TextField(verbose_name="Müraciət")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Göndərilmə tarixi")

    class Meta:
        verbose_name = "Qəbul müraciəti"
        verbose_name_plural = "Qəbul müraciətləri"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} {self.surname} ({self.phone})"
