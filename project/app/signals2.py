from django.db.models.signals import post_save
from django.core.mail import send_mail
from django.contrib.auth.models import User
from django.dispatch import receiver


@receiver(post_save,sender=User)
def send_welcome_email(sender,instance,created,**kwargs):
    if created:
        send_mail(
            subject='Welcome to Task Tracker',
            message=f'Hey{instance.username},thank you for registering',
            from_email='admin@tasktracker.com',
            recipient_list={instance.email},
            fail_silently=False
        )