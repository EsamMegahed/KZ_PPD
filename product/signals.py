from .models import *
from django.db.models.signals import pre_save, post_save,post_delete,pre_delete,m2m_changed
from django.dispatch import receiver
from django.utils import timezone
from datetime import timedelta


@receiver(pre_save, sender=NestedPlan)
def update_plan_after_save(sender, instance, **kwargs):
    if instance.pk:
        try:
            # Get the original instance before the save
            original_instance = NestedPlan.objects.get(pk=instance.pk)
            
            # Check if package_size has changed
            if original_instance.package_size != instance.package_size:
                # Package size has changed - do your logic for the old package size
                if hasattr(original_instance, 'package_size'):
                    product = original_instance.product
                    nested_plan_pks = list(NestedPlan.objects.filter(product=product)
                                          .exclude(pk=instance.pk)
                                          .values_list('package_size__pk', flat=True))
                    
                    # If the old package size isn't used by other NestedPlans for this product
                    if original_instance.package_size.pk not in nested_plan_pks:
                        # And if the old package size is still in the product's package sizes
                        if original_instance.package_size in product.package_size.all():
                            product.package_size.remove(original_instance.package_size)
                            product.save()
                # Now handle the new package size if needed
                # (your existing logic for the new package size)
                if hasattr(instance, 'package_size'):
                    product = instance.product
                    nested_plan_pks = list(NestedPlan.objects.filter(product=product)
                                          .exclude(pk=instance.pk)
                                          .values_list('package_size__pk', flat=True))
                    package_size = instance.package_size
                    if package_size.pk not in nested_plan_pks:
                        if package_size in product.package_size.all():
                            product.package_size.remove(package_size)
                            product.save()
        except NestedPlan.DoesNotExist:
            pass  # New instance being created
    
    # If this is a new instance, just run your existing logic
    else:
        if hasattr(instance, 'package_size'):
            product = instance.product
            nested_plan_pks = list(NestedPlan.objects.filter(product=product)
                                  .exclude(pk=instance.pk)
                                  .values_list('package_size__pk', flat=True))
            package_size = instance.package_size
            if package_size.pk not in nested_plan_pks:
                if package_size in product.package_size.all():
                    product.package_size.remove(package_size)
                    product.save()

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