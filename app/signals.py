from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from .models import Movie, User
from django.conf import settings

@receiver(post_save, sender=Movie)
def send_new_movie_email(sender, instance, created, **kwargs):
    if created:
        users = User.objects.all()
        for user in users:
            send_mail(
                subject=f"Yangi film qo'shildi: {instance.title}",
                message=f"Salom {user.username}! Yangi film qo'shildi: {instance.title}\nTavsifi: {instance.description}",
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=[user.email],
                fail_silently=True,
            )
