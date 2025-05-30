from django.db import models
from django.utils.translation import gettext as _
import os
from django.utils import timezone
from project import settings
from django.core.validators import FileExtensionValidator
from django.db.models import Sum, Exists, OuterRef
# Create your models here.

ACTIVE_INGRADINT_UNIT_CHOICES = (
    ('g', 'g'),
    ('kg', 'kg'),
    ('mL', 'mL'),
    ('L', 'L'),
)


class Category(models.Model):
    name = models.CharField(_("Category"),max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    Updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class ActiveIngredint(models.Model):
    active_ingredint_name = models.CharField(_("Active Ingredint Name"),max_length=250)
    def __str__(self):
        return self.active_ingredint_name
    
    class Meta:
        ordering = ['active_ingredint_name']



class ActiveIngredintPercentage(models.Model):
    active_ingredint = models.ForeignKey(ActiveIngredint,related_name='active_ingredint',on_delete=models.CASCADE)
    weight = models.FloatField()
    product = models.ForeignKey('Product',related_name='active_ingredint_percentage',on_delete=models.CASCADE)
    unit = models.CharField(_("Active Ingredint Unit"),choices=ACTIVE_INGRADINT_UNIT_CHOICES,max_length=250)

    def __str__(self):
        return f'{self.product} | {self.active_ingredint} | {self.weight} | {self.unit}'
    
    def save(self, **kwargs):
        if self.unit == 'kg':
            self.weight *= 1000 
            self.unit = 'g'
        if self.unit == 'L':
            self.weight *= 1000 
            self.unit = 'mL'

        product = Product.objects.get(pk=self.product.pk)
        product.save()
        super().save(**kwargs)
   

class PackageSize(models.Model):
    package_name = models.CharField(_("Package Name"),max_length=250)
    size = models.CharField(_("Package Size"),max_length=250,null=True,blank=True)

    def __str__(self):
        return f'{self.package_name } : {self.size}'

def agriclture_records_upload_path(instance, filename):

    return f'Agriclture_Records/{instance.record_name}/{filename}'


class AgricltureRecords(models.Model):
    record_name = models.CharField(_("Registration Name"),max_length=100)
    image = models.FileField(upload_to=agriclture_records_upload_path,
                                  validators=[FileExtensionValidator(
                                      ['png', 'jpg', 'webp', 'apng', 'avif', 'jpeg']
                                      )])
    product = models.ForeignKey('Product',related_name='agriclture_records',on_delete=models.CASCADE)
    start_date = models.DateField(null=True,blank=True)
    end_date = models.DateField(null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    Updated_at = models.DateTimeField(auto_now=True)
    active = models.BooleanField(default=False)

    @property
    def relative_path(self):
        return os.path.relpath(self.image.url, settings.MEDIA_ROOT)
    
    @property
    def Check_active(self, save=True):
        """Automatically checks if today is between start and end dates"""
        today = timezone.now().date()
        # if self.start_date <= today <= self.end_date:
        if self.start_date <= today <= self.end_date :
            self.active = True
            self.save()
            return True
        else :
            self.active = False
            self.save()
            return False
    
    def __str__(self):
        return self.record_name
    
    def save(self, **kwargs):
        product = Product.objects.get(pk=self.product.pk)
        product.save()
        super().save(**kwargs)
    
    
def product_file_upload_path(instance, filename):

    return f'Product_Files/{instance.product.title}/{filename}'


class ProductFile(models.Model):
    file_name = models.CharField(_("File Name"),max_length=100)
    file = models.FileField(upload_to=product_file_upload_path)
    product = models.ForeignKey('Product',related_name='product_file',on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    Updated_at = models.DateTimeField(auto_now=True)

    @property
    def relative_path(self):
        return os.path.relpath(self.file.url, settings.MEDIA_ROOT)
    
    def __str__(self):
        return self.file_name
    
    def save(self, **kwargs):
        super().save(**kwargs)
        product = Product.objects.get(pk=self.product.pk)
        product.save()
        

class BasePlan(models.Model):
    january = models.PositiveIntegerField(_("January"),default=0,null=True,blank=True)
    february  = models.PositiveIntegerField(_("February"),default=0,null=True,blank=True)
    march  = models.PositiveIntegerField(_("March"),default=0,null=True,blank=True)
    april = models.PositiveIntegerField(_("April"),default=0,null=True,blank=True)
    may = models.PositiveIntegerField(_("May"),default=0,null=True,blank=True)
    june = models.PositiveIntegerField(_("June"),default=0,null=True,blank=True)
    july = models.PositiveIntegerField(_("July"),default=0,null=True,blank=True)
    august = models.PositiveIntegerField(_("August"),default=0,null=True,blank=True)
    september = models.PositiveIntegerField(_("September"),default=0,null=True,blank=True)
    october = models.PositiveIntegerField(_("October"),default=0,null=True,blank=True)
    november = models.PositiveIntegerField(_("November"),default=0,null=True,blank=True)
    december = models.PositiveIntegerField(_("December"),default=0,null=True,blank=True)
    description = models.TextField(_("Description"),null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    Updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

    @property
    def quantity_sum(self):
        data = [
            self.january,
            self.february,
            self.march,
            self.april,
            self.may,
            self.june,
            self.july,
            self.august,
            self.september,
            self.october,
            self.november,
            self.december,
            ]
        
        quantity = sum(data)
        return int(quantity)
    
class Plan(BasePlan):
    
    product = models.OneToOneField('Product',related_name='product_plan',on_delete=models.CASCADE)
    
    def __str__(self):
        return str(self.quantity_sum)
    
    @property
    def update_fields(self):
        nested_plans = NestedPlan.objects.filter(product__pk=self.product.pk)

        monthly_sums = nested_plans.aggregate(
            january=Sum('january'),
            february=Sum('february'),
            march=Sum('march'),
            april=Sum('april'),
            may=Sum('may'),
            june=Sum('june'),
            july=Sum('july'),
            august=Sum('august'),
            september=Sum('september'),
            october=Sum('october'),
            november=Sum('november'),
            december=Sum('december')
        )

        self.january = monthly_sums.get('january') or 0
        self.february = monthly_sums.get('february') or 0
        self.march = monthly_sums.get('march') or 0
        self.april = monthly_sums.get('april') or 0
        self.may = monthly_sums.get('may') or 0
        self.june = monthly_sums.get('june') or 0
        self.july = monthly_sums.get('july') or 0
        self.august = monthly_sums.get('august') or 0
        self.september = monthly_sums.get('september') or 0
        self.october = monthly_sums.get('october') or 0
        self.november = monthly_sums.get('november') or 0
        self.december = monthly_sums.get('december') or 0
        
        return None

    def save(self, **kwargs):
        self.update_fields
        super().save(**kwargs)
        product = Product.objects.get(id=self.product.id)
        product.plan_quantity = self.quantity_sum
        product.plan_description = self.description
        product.save()
       

class NestedPlan(BasePlan):
    product = models.ForeignKey('Product',related_name='product_nested_plan',on_delete=models.CASCADE)
    package_size = models.ForeignKey(PackageSize,related_name='package_nested_plan',on_delete=models.SET_NULL,null=True)
    is_has_record = models.BooleanField(default=False)

    def __str__(self):
        return str(f"{self.product} | {self.quantity_sum} For {self.package_size}")
    
    def months_quantity(self):
        months = {}
        months['january'] = self.january
        months['february'] = self.february,
        months['march'] = self.march,
        months['april'] = self.april,
        months['may'] = self.may,
        months['june'] = self.june,
        months['july'] = self.july,
        months['august'] = self.august,
        months['september'] = self.september,
        months['october'] = self.october,
        months['november'] = self.november,
        months['december'] = self.december,
        return months
    
    def save(self, **kwargs):
        super().save(**kwargs)
        product = Product.objects.get(id=self.product.id)
        product.package_size.add(self.package_size)
        product.save()
        plan = Plan.objects.get(product=product)
        plan.save()

class PlanHistory(BasePlan):
    year = models.DateField(null=True,blank=True)
    quantity = models.IntegerField(default=0,null=True,blank=True)
    product = models.ForeignKey('Product',related_name='product_plan_history',on_delete=models.CASCADE)


    def __str__(self):
        return str(f"{self.product} | {self.year}")

    
    @property
    def update_fields(self):
        nested_plans = NestedPlanHistory.objects.filter(plan_history__pk=self.pk)

        monthly_sums = nested_plans.aggregate(
            january=Sum('january'),
            february=Sum('february'),
            march=Sum('march'),
            april=Sum('april'),
            may=Sum('may'),
            june=Sum('june'),
            july=Sum('july'),
            august=Sum('august'),
            september=Sum('september'),
            october=Sum('october'),
            november=Sum('november'),
            december=Sum('december')
        )

        self.january = monthly_sums.get('january') or 0
        self.february = monthly_sums.get('february') or 0
        self.march = monthly_sums.get('march') or 0
        self.april = monthly_sums.get('april') or 0
        self.may = monthly_sums.get('may') or 0
        self.june = monthly_sums.get('june') or 0
        self.july = monthly_sums.get('july') or 0
        self.august = monthly_sums.get('august') or 0
        self.september = monthly_sums.get('september') or 0
        self.october = monthly_sums.get('october') or 0
        self.november = monthly_sums.get('november') or 0
        self.december = monthly_sums.get('december') or 0
        
        return None

    def save(self, **kwargs):
        self.update_fields
        self.quantity = self.quantity_sum
        super().save(**kwargs)
        


class NestedPlanHistory(BasePlan):
    plan_history = models.ForeignKey('PlanHistory',related_name='plan_history_nested_plan',on_delete=models.CASCADE)
    package_size = models.ForeignKey(PackageSize,related_name='package_nested_plan_history',on_delete=models.SET_NULL,null=True)
    is_has_record = models.BooleanField(default=False)

    def __str__(self):
        return str(f" {self.plan_history} | {self.quantity_sum} For {self.package_size}")

    def save(self, **kwargs):
        super().save(**kwargs)
        plan_history = PlanHistory.objects.get(pk=self.plan_history.pk)
        plan_history.save()

    def delete(self, *args, **kwargs):
        super().delete(*args, **kwargs)
        plan_history = PlanHistory.objects.get(pk=self.plan_history.pk)
        plan_history.save()



def product_image_upload_path(instance, filename):

    return f'Product_Images/{instance.title}/{filename}'



class Product(models.Model):
    title = models.CharField(_("Title"),max_length=250)
    sub_title = models.CharField(_("Sub Title"),max_length=250)
    description = models.TextField(_("Description"),null=True,blank=True)
    image = models.ImageField(upload_to=product_image_upload_path,
                                  validators=[FileExtensionValidator(
                                      ['png', 'jpg', 'webp', 'apng', 'avif', 'jpeg']
                                      )])
    lot = models.TextField(_("LOT"),blank=True,null=True)
    advantge = models.TextField(_("Advantge"),blank=True,null=True)
    pre_harvest_heriod = models.TextField(_("Pre Harvest Heriod"),blank=True,null=True)
    category = models.ForeignKey(Category,related_name='category',on_delete=models.SET_NULL,null=True)
    package_size = models.ManyToManyField(PackageSize,related_name='package_size_m2m',blank=True)
    plan_quantity= models.IntegerField(_("Plan Quantity"),default=0,blank=True,null=True)
    plan_description = models.TextField(_("Plan Description"),blank=True,null=True)
    is_has_record = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    Updated_at = models.DateTimeField(auto_now=True)


    def __str__(self):
        return str(self.title)

   
    def relative_path(self):
        return os.path.relpath(self.image.url, settings.MEDIA_ROOT)
    
    def check_for_active_records(self):
        """Check if this product has any active agriculture records"""
        return self.agriclture_records.filter(active=True).exists()

    # @classmethod
    # def check_for_active_recordss(cls):
    #     return cls.objects.annotate(
    #     has_active_records=Exists(
    #         AgricltureRecords.objects.filter(
    #             product=OuterRef('pk'),
    #             active=True
    #         )
    #     )
    # )

    class Meta:
        indexes = [
            models.Index(fields=['title']),
            models.Index(fields=['category']),
            models.Index(fields=['plan_quantity']), 
            models.Index(fields=['image']), 
        ]