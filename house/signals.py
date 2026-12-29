from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import *


@receiver(post_save,sender=Order)
def order_created(sender,instance,created, **kwargs):
    if created:
        print("New Order created:", instance.id)


@receiver(post_delete,sender=Order)
def order_deleted(sender, instance, **kwargs):
    print("Order deleted:", instance.id)