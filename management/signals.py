from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Order
from django.core.mail import send_mail
 
@receiver(post_save, sender=Order)
def notify(sender, instance, created, **kwargs):
        print(f"Order created for {instance.customer}")
        send_mail(
            subject="order created",
            message="creating your order.",
            from_email="lakhan@gmail.com",
            recipient_list=["arun@gmail.com"],
            fail_silently= False
            
        )