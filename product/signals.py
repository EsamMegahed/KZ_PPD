from .models import *
from django.db.models.signals import pre_save, post_save,post_delete,pre_delete,m2m_changed
from django.dispatch import receiver
from django.utils import timezone
from datetime import timedelta

@receiver(pre_delete, sender=NestedPlan)
def update_plan_before_delete(sender, instance, **kwargs):
    if hasattr(instance, 'package_size'):
        product = instance.product
        nested_plan_pks  = list(NestedPlan.objects.filter(product=product)
                          .exclude(pk=instance.pk)
                          .values_list('package_size__pk', flat=True))
        package_size = instance.package_size
        if package_size.pk not in nested_plan_pks:
            if package_size in product.package_size.all():
                product.package_size.remove(package_size)
                product.save()
    

@receiver(post_delete, sender=NestedPlan)
def update_plan_after_delete(sender, instance, **kwargs):
    if hasattr(instance, 'product') and instance.product:
        plan = Plan.objects.filter(product=instance.product).first()
        if plan:  # Check if a Plan exists
            plan.save()
        

@receiver(post_save, sender=Product)
def create_plan_when_product_create(sender, instance, created, **kwargs):
    if created:
        Plan.objects.create(
            product = instance
        )