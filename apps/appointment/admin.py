from django.contrib import admin
from .models import Appointment

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("name", "surname", "phone", "email", "created_at")
    search_fields = ("name", "surname", "phone", "email")
    list_filter = ("created_at",)
