from django import forms
from product.models import Product,NestedPlan
from django.utils.translation import gettext_lazy as _


#----- Start Product -----


MONTHS_CHOICES = [
    ('january', 'January'),
    ('february', 'February'),
    ('march', 'March'),
    ('april', 'April'),
    ('may', 'May'),
    ('june', 'June'),
    ('july', 'July'),
    ('august', 'August'),
    ('september', 'September'),
    ('october', 'October'),
    ('november', 'November'),
    ('december', 'December'),
    
]


class GeneralPlanReportForm(forms.Form):
    months = forms.MultipleChoiceField(
        choices=MONTHS_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=False
    )
   
    products = forms.ModelMultipleChoiceField(
        queryset=Product.objects.all().order_by('-plan_quantity'),
        widget=forms.CheckboxSelectMultiple(attrs={
            'class': 'item-checkbox'
        }),
        required=False
    )
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add the product data to the form instance
        self.product_data = {p.id: p for p in self.fields['products'].queryset}





class NestedPlanReportForm(forms.Form):
    months = forms.MultipleChoiceField(
        choices=MONTHS_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=False
    )
    products = forms.ModelMultipleChoiceField(
        queryset=NestedPlan.objects.all().order_by('-product'),
        widget=forms.CheckboxSelectMultiple(attrs={
            'class': 'item-checkbox'
        }),
        required=False
    )
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add the product data to the form instance
        self.product_data = {p.id: p for p in self.fields['products'].queryset}