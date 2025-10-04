from django.shortcuts import render, redirect
from django.contrib import messages
from .models import ContactMessage

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        # Formu validate et
        if name and email and message:
            ContactMessage.objects.create(
                name=name,
                email=email,
                message=f"{subject}\n\n{message}" if subject else message
            )
            messages.success(request, 'Mesajınız uğurla göndərildi!')
            return redirect('contact')
        else:
            messages.error(request, 'Zəhmət olmasa bütün xanaları doldurun.')
    
    # Əlaqə məlumatlarını əldə et
    
    
    
    
    return render(request, 'pages/contact/contact.html')