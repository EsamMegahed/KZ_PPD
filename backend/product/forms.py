from django import forms
from .models import *
from django.utils.translation import gettext_lazy as _


#----- Start Product -----

class ProductCreateForm(forms.ModelForm):
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for visible in self.visible_fields():
            visible.field.widget.attrs["style"] = "text-align: right; direction: rtl;"
        self.fields['image'].widget.attrs.update({
            'class': 'btn btn-outline-info btn-block ',
            'placeholder': 'Enter Product Image',
        })
    
    image = forms.FileField(label= _('Image'))
    class Meta:
        model = Product
        fields = [
            'title',
            'sub_title',
            'category',
            'description',
            'lot',
            'image',
            ]


class ProductUpdateForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for visible in self.visible_fields():
            visible.field.widget.attrs["style"] = "text-align: right; direction: rtl;"
        self.fields['image'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Enter Product Image',
            
        })
    image = forms.FileField(label= _('Image'))
    class Meta:
        model = Product
        fields = [
            'title',
            'sub_title',
            'category',
            'description',
            'image',
            'lot',
            'advantge',
            'pre_harvest_heriod',
            ]
#----- End Product -----

# class PlanCreateForm(forms.ModelForm):

#     # year = forms.DateField(
#     #     label=_('Date Of Plan'),
#     #     required=True,
#     #     widget=forms.DateInput(format="%Y-%m-%d", attrs={"type": "date"}),
#     #     input_formats=["%Y-%m-%d"],)

#     class Meta:
#         model = Plan
#         fields = [
#             # 'year',
#             # 'description',
#             ]
        
class NestedPlanForm(forms.ModelForm):
    class Meta:
        model = NestedPlan
        fields = [
            'january',
            'february',
            'march',
            'april',
            'may',
            'june',
            'july',
            'august',
            'september',
            'october',
            'november',
            'december',
            'package_size',
            'is_has_record',
            ]
        
class NestedPlanUpdateForm(forms.ModelForm):
    class Meta:
        model = NestedPlan
        fields = [
            'january',
            'february',
            'march',
            'april',
            'may',
            'june',
            'july',
            'august',
            'september',
            'october',
            'november',
            'december',
            'package_size',
            'is_has_record',
            ]


class PlanHistoryForm(forms.ModelForm):
    class Meta:
        model = PlanHistory
        fields = ['id']


class PlanHistoryCreateForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for visible in self.visible_fields():
            visible.field.widget.attrs["style"] = "text-align: right; direction: rtl;"
    year = forms.DateField(
        label=_('Date of Sessions'),
        required=True,
        widget=forms.DateInput(format="%Y-%m-%d", attrs={"type": "date"}),
        input_formats=["%Y-%m-%d"],)

    class Meta:
        model = PlanHistory
        fields = [
            'year',
            'description',
            
            ]


class PlanHistoryFormChoice(forms.Form):
    product_plan = forms.ModelChoiceField(
        queryset=PlanHistory.objects.none(),
        label="Select A Year Of Plan",
        empty_label="Choose a Plan",  # Optional: Adds a blank choice
        widget=forms.Select(attrs={'class': 'form-control'})  # Optional: Customize widget
    )
    def __init__(self, *args, **kwargs):
        product = kwargs.pop('product', None)  # Get the product from kwargs
        super(PlanHistoryFormChoice, self).__init__(*args, **kwargs)
        
        if product:
            self.fields['product_plan'].queryset = PlanHistory.objects.filter(product=product)


class NestedPlanHistoryForm(forms.ModelForm):
    class Meta:
        model = NestedPlanHistory
        fields = [
            'january',
            'february',
            'march',
            'april',
            'may',
            'june',
            'july',
            'august',
            'september',
            'october',
            'november',
            'december',
            'package_size',
            'is_has_record',
            ]




class ActiveIngredintPercentageCreateForm(forms.ModelForm):

    class Meta:
        model = ActiveIngredintPercentage
        fields = [
            'active_ingredint',
            'unit',
            'weight',
            ]
 
class CategoryCreateForm(forms.ModelForm):

    class Meta:
        model = Category
        fields = [
            'name',
            ]
        

class ActiveIngredintCreateForm(forms.ModelForm):

    class Meta:
        model = ActiveIngredint
        fields = [
            'active_ingredint_name',
            ]

class PackageSizeCreateForm(forms.ModelForm):

    class Meta:
        model = PackageSize
        fields = [
            'package_name',
            'size',
            ]
        

class AgricltureRecordsCreateForm(forms.ModelForm):
    start_date = forms.DateField(
        label=_('Date Of Start'),
        required=True,
        widget=forms.DateInput(format="%Y-%m-%d", attrs={"type": "date"}),
        input_formats=["%Y-%m-%d"],)
    
    end_date = forms.DateField(
        label=_('Date Of End'),
        required=True,
        widget=forms.DateInput(format="%Y-%m-%d", attrs={"type": "date"}),
        input_formats=["%Y-%m-%d"],)
    
    class Meta:
        model = AgricltureRecords
        fields = [
            'record_name',
            'image',
            'start_date',
            'end_date',
        ]

class ProductFileCreateForm(forms.ModelForm):
    class Meta:
        model = ProductFile
        fields = [
            'file_name',
            'file',
        ]