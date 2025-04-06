from django import forms
from product.models import Product
from django.utils.translation import gettext_lazy as _


#----- Start Product -----

class ReportSelectFieldsForm(forms.Form):
   
   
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