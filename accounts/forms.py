from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
from django.utils.translation import gettext_lazy as _

User = get_user_model()

class UserCreateForm(UserCreationForm):
    class Meta:
        model= User
        fields = ['username','email','phone_number','image','password1','password2']
    
    

class UserEditForm(forms.ModelForm):
    class Meta:
        model= User
        fields = ['first_name','last_name','email','phone_number','image']



class UserPasswordChangeForm(forms.Form):
    new_password = forms.CharField(label=_('New Password'),widget=forms.PasswordInput())
    confirm_password = forms.CharField(label=_('Confirm Password'),widget=forms.PasswordInput())



class UserPermissionForm(forms.ModelForm):
    class Meta:
        model= User
        fields = ['role','is_active']


