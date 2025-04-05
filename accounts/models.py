from django.db import models
from django.utils.translation import gettext as _
from django.contrib.auth.models import AbstractUser
import random
import uuid
# Create your models here.


USER_ROLE_CHOICES = (
    ('Admin', 'Admin'),
    ('Team Leader', 'Team Leader'),
    ('Data Entry', 'Data Entry'),
)


# class User(AbstractUser):
#     role = models.CharField(_("Role"), max_length=20, choices=USER_ROLE_CHOICES, null=True)
#     phone_number = models.CharField(_("Phone Number"), max_length=14,null=True,blank=True)
#     is_active = models.BooleanField(default=False,null=True,blank=True)
#     #serial_number = models.CharField(max_length=8,default=generate_unique_serial_number)

   

