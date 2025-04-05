from .models import *
from django.db.models.signals import pre_save, post_save
from django.dispatch import receiver
from django.utils import timezone
from datetime import timedelta



# @receiver(pre_save, sender=NestedPlan)
# def update_product_quntity(sender, instance, created, **kwargs):
    
#     if instance.pk:
#         nested_plan = sender.objects.get(pk=instance.pk)
#         product = Product.objects.get(id=nested_plan.product.id)
#         plan = Plan.objects.get(product=product)
#         plan.save()
  