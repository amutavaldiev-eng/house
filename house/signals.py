from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import *
from django.core.cache import cache
from django.db import transaction

@receiver(post_save,sender=Order)
def order_created(sender,instance,created, **kwargs):
    if created:
        print("New Order created:", instance.id)


@receiver(post_delete,sender=Order)
def order_deleted(sender, instance, **kwargs):
    print("Order deleted:", instance.id)
    
    
@receiver([post_save,post_delete],sender=Category)
def clear_categories_cache(sender, **kwargs):
    transaction.on_commit(lambda: cache.delete("categories:list"))