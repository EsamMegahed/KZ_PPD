from django.contrib import admin
from .models import *
# Register your models here.


admin.site.register(Category)
admin.site.register(ActiveIngredint)
admin.site.register(ActiveIngredintPercentage)
admin.site.register(PackageSize)
admin.site.register(Plant)
admin.site.register(CropAndUses)
admin.site.register(AgricltureRecords)
admin.site.register(ProductFile)
admin.site.register(Plan)
admin.site.register(PlanHistory)
admin.site.register(Product)
admin.site.register(NestedPlan)