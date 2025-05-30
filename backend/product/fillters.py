import django_filters
from.models import *

class ProductFilter(django_filters.FilterSet):
    title = django_filters.CharFilter(lookup_expr='icontains')
    plan_quantity = django_filters.RangeFilter()
    active_ingredient = django_filters.ModelMultipleChoiceFilter(
        field_name='active_ingredint_percentage__active_ingredint',
        queryset=ActiveIngredint.objects.all(),
        label="Active Ingredient",
        conjoined=False,
    )
    class Meta:
        model = Product
        fields = [
            'title',
            'category',
            'package_size',
            'active_ingredient',
            'plan_quantity',
            ]
        
   