from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Appointment

def appointment(request):
    if request.method == "POST":
        name = request.POST.get("name")
        surname = request.POST.get("surname")
        phone = request.POST.get("phone")
        email = request.POST.get("email")
        message = request.POST.get("message")

        Appointment.objects.create(
            name=name,
            surname=surname,
            phone=phone,
            email=email,
            message=message
        )

        messages.success(request, "Müraciətiniz uğurla göndərildi!")
        return redirect("appointment")

    return render(request, "pages/appointment/appointment.html")
