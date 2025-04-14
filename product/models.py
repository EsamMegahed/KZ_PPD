from django.db import models
from django.utils.translation import gettext as _
import os
from project import settings
from django.core.validators import FileExtensionValidator
from django.db.models import Sum
# Create your models here.

ACTIVE_INGRADINT_UNIT_CHOICES = (
    ('gram', 'gram'),
    ('kilo grams', 'kilo grams'),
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



class ActiveIngredintPercentage(models.Model):
    active_ingredint = models.ForeignKey(ActiveIngredint,related_name='active_ingredint',on_delete=models.SET_NULL,null=True)
    weight = models.FloatField()
    product = models.ForeignKey('Product',related_name='active_ingredint_percentage',on_delete=models.SET_NULL,null=True)
    unit = models.CharField(_("Active Ingredint Unit"),choices=ACTIVE_INGRADINT_UNIT_CHOICES,max_length=250)

    def __str__(self):
        return f'{self.product} | {self.active_ingredint} | {self.weight} | Gram'
    
    def save(self, **kwargs):
        if self.unit == 'kilo grams':
            self.weight *= 1000 
            self.unit == 'gram'

        product = Product.objects.get(pk=self.product.pk)
        product.save()
        super().save(**kwargs)
   

class PackageSize(models.Model):
    package_name = models.CharField(_("Package Name"),max_length=250)
    size = models.CharField(_("Package Size"),max_length=250,null=True,blank=True)

    def __str__(self):
        return f'{self.package_name } : {self.size}'

class Plant(models.Model):
    plant_name = models.CharField(_("Plant Name"),max_length=100)

    def __str__(self):
        return self.plant_name


class CropAndUses(models.Model):
    plant = models.ForeignKey(Plant,related_name='plant',on_delete=models.SET_NULL,null=True)
    insect = models.CharField(_("Insect"),max_length=250)
    uses = models.TextField(_("Uses"))
    product = models.ForeignKey('Product',related_name='crops_and_uses',on_delete=models.CASCADE)

    def __str__(self):
        return f'plant : {self.plant} | insect : {self.insect} '

class AgricltureRecords(models.Model):
    record_name = models.CharField(_("Record Name"),max_length=100)
    image = models.FileField(upload_to='Agriclture Records/',
                                  validators=[FileExtensionValidator(
                                      ['png', 'jpg', 'webp', 'apng', 'avif', 'jpeg']
                                      )])
    product = models.ForeignKey('Product',related_name='agriclture_records',on_delete=models.SET_NULL,null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    Updated_at = models.DateTimeField(auto_now=True)

    @property
    def relative_path(self):
        return os.path.relpath(self.image.url, settings.MEDIA_ROOT)
    
    def __str__(self):
        return self.record_name
    
    def save(self, **kwargs):
        product = Product.objects.get(pk=self.product.pk)
        product.save()
        super().save(**kwargs)
    
    
def product_file_upload_path(instance, filename):
    # Assuming you have a ForeignKey to a Product model
    
    # instance.product.title will be used to create a folder for each product
    return f'Product_Files/{instance.product.title}/{filename}'


class ProductFile(models.Model):
    file_name = models.CharField(_("File Name"),max_length=100)
    file = models.FileField(upload_to=product_file_upload_path,blank=True,null=True)
    product = models.ForeignKey('Product',related_name='product_file',on_delete=models.SET_NULL,null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    Updated_at = models.DateTimeField(auto_now=True)

    @property
    def relative_path(self):
        return os.path.relpath(self.file.url, settings.MEDIA_ROOT)
    
    def __str__(self):
        return self.file_name
    
    def save(self, **kwargs):
        product = Product.objects.get(pk=self.product.pk)
        product.save()
        super().save(**kwargs)

class Plan(models.Model):
    year = models.DateField(_("Date Of Plan"),null=True,blank=True)
    Description = models.TextField(_("Description"))
    january = models.IntegerField(_("January"),default=0,null=True,blank=True)
    february  = models.IntegerField(_("February"),default=0,null=True,blank=True)
    march  = models.IntegerField(_("March"),default=0,null=True,blank=True)
    april = models.IntegerField(_("April"),default=0,null=True,blank=True)
    may = models.IntegerField(_("May"),default=0,null=True,blank=True)
    june = models.IntegerField(_("June"),default=0,null=True,blank=True)
    july = models.IntegerField(_("July"),default=0,null=True,blank=True)
    august = models.IntegerField(_("August"),default=0,null=True,blank=True)
    september = models.IntegerField(_("September"),default=0,null=True,blank=True)
    october = models.IntegerField(_("October"),default=0,null=True,blank=True)
    november = models.IntegerField(_("November"),default=0,null=True,blank=True)
    december = models.IntegerField(_("December"),default=0,null=True,blank=True)
    product = models.OneToOneField('Product',related_name='product_plan',on_delete=models.SET_NULL,null=True)
    
    def __str__(self):
        return str(self.quantity_sum)
    
    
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
    @property
    def update_fields(self):
        product = Product.objects.get(id=self.product.id)
        nested_plans = NestedPlan.objects.filter(product=product)

        january = 0
        february = 0
        march = 0
        april = 0
        may = 0
        june = 0
        july = 0
        august = 0
        september = 0
        october = 0
        november = 0
        december = 0

        for plan in nested_plans:
            january += plan.january
            february += plan.february
            march += plan.march
            april += plan.april
            may += plan.may
            june += plan.june
            july += plan.july
            august += plan.august
            september += plan.september
            october += plan.october
            november += plan.november
            december += plan.december

        self.january = january
        self.february = february
        self.march = march
        self.april = april
        self.may = may
        self.june = june
        self.july = july
        self.august = august
        self.september = september
        self.october = october
        self.november = november
        self.december = december
        return

    def save(self, **kwargs):
        self.update_fields
        product = Product.objects.get(id=self.product.id)
        product.plan_quantity = self.quantity_sum
        product.plan_description = self.Description
        product.save()
       
        super().save(**kwargs)
    
    
    
class NestedPlan(models.Model):
    january = models.IntegerField(_("January"),default=0)
    february  = models.IntegerField(_("February"),default=0)
    march  = models.IntegerField(_("March"),default=0)
    april = models.IntegerField(_("April"),default=0)
    may = models.IntegerField(_("May"),default=0)
    june = models.IntegerField(_("June"),default=0)
    july = models.IntegerField(_("July"),default=0)
    august = models.IntegerField(_("August"),default=0)
    september = models.IntegerField(_("September"),default=0)
    october = models.IntegerField(_("October"),default=0)
    november = models.IntegerField(_("November"),default=0)
    december = models.IntegerField(_("December"),default=0)
    product = models.ForeignKey('Product',related_name='product_nested_plan',on_delete=models.CASCADE)
    package_size = models.ForeignKey(PackageSize,related_name='package_nested_plan',on_delete=models.SET_NULL,null=True)
   
    def __str__(self):
        return str(f"{self.product} | {self.quantity_sum} For {self.package_size}")
    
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

    def delete(self, **kwargs):
        super().delete(**kwargs)
        product = Product.objects.get(id=self.product.id)
        product.package_size.remove(self.package_size)
        

class PlanHistory(models.Model):
    year = models.DateField(null=True,blank=True)
    quantity = models.IntegerField(default=0,null=True,blank=True)
    Description = models.TextField(_("Description"))
    january = models.IntegerField(_("January"),default=0)
    february  = models.IntegerField(_("February"),default=0)
    march  = models.IntegerField(_("March"),default=0)
    april = models.IntegerField(_("April"),default=0)
    may = models.IntegerField(_("May"),default=0)
    june = models.IntegerField(_("June"),default=0)
    july = models.IntegerField(_("July"),default=0)
    august = models.IntegerField(_("August"),default=0)
    september = models.IntegerField(_("September"),default=0)
    october = models.IntegerField(_("October"),default=0)
    november = models.IntegerField(_("November"),default=0)
    december = models.IntegerField(_("December"),default=0)
    product = models.ForeignKey('Product',related_name='product_plan_history',on_delete=models.SET_NULL,null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    Updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return str(self.year)
    @property
    def quantity_sum_old_plan(self):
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
    
    def save(self, **kwargs):
        self.quantity = self.quantity_sum_old_plan
        product = Product.objects.get(pk=self.product.pk)
        product.save()
        super().save(**kwargs)

class Product(models.Model):
    title = models.CharField(_("Title"),max_length=250)
    sub_title = models.CharField(_("Sub Title"),max_length=250)
    description = models.TextField(_("Description"))
    image = models.ImageField(upload_to='Product Images/',
                                  validators=[FileExtensionValidator(
                                      ['png', 'jpg', 'webp', 'apng', 'avif', 'jpeg']
                                      )])
    advantge = models.TextField(_("Advantge"),blank=True,null=True)
    pre_harvest_heriod = models.TextField(_("Pre Harvest Heriod"),blank=True,null=True)
    category = models.ForeignKey(Category,related_name='category',on_delete=models.SET_NULL,null=True,blank=True)
    package_size = models.ManyToManyField(PackageSize,related_name='package_size_m2m',blank=True)
    plan_quantity= models.IntegerField(_("Plan Quantity"),default=0,blank=True,null=True)
    plan_description = models.TextField(_("Plan Description"),blank=True,null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    Updated_at = models.DateTimeField(auto_now=True)

    # objects=ProductManger()

    def __str__(self):
        return str(self.title)

   
    def relative_path(self):
        return os.path.relpath(self.image.url, settings.MEDIA_ROOT)