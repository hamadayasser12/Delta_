from django.conf import settings
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import ContactMessage
from django.core.mail import send_mail



def index(request):

    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        # حفظ الرسالة في الداتا بيز
        ContactMessage.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )

        # ارسال ايميل للادمن
        send_mail(
            subject=f'رسالة جديدة: {subject}',
            message=f'الاسم: {name}\nالإيميل: {email}\nالرسالة:\n{message}',
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[settings.EMAIL_HOST_USER],
            fail_silently=False,
        )

        messages.success(request, 'تم إرسال رسالتك بنجاح ✅')
        return redirect('home')

    return render(request, 'universities/index.html')

def delta_view(request):
    return render(request, 'universities/delta-university.html')


def sphinx_view(request):
    return render(request, 'universities/sphinx-university.html')


def nile_view(request):
    return render(request, 'universities/nile-valley.html')
