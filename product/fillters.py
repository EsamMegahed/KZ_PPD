import django_filters
from.models import *

class ProductFilter(django_filters.FilterSet):
    title = django_filters.CharFilter(lookup_expr='icontains')
    active_ingredint = django_filters.ModelChoiceFilter(queryset=ActiveIngredint.objects.all(), method="active_ingredint")
    plan_quantity = django_filters.RangeFilter()

    class Meta:
        model = Product
        fields = [
            'title',
            'category',
            'package_size',
            'plan_quantity',
            ]
        
    def active_ingredint(self, queryset, name, value):
        queryset = queryset.active_ingredint(value)
        return queryset