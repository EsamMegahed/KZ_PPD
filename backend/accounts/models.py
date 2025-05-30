from django.db import models
from django.utils.translation import gettext as _
from django.contrib.auth.models import AbstractUser,BaseUserManager
from django.core.validators import FileExtensionValidator
from django.contrib.auth import get_user_model
import uuid
import random
import string
from django.templatetags.static import static
# Create your models here.


USER_ROLE_CHOICES = (
    ('admin', 'admin'),
    ('manger', 'manger'),
    ('viwer', 'viwer'),
    ('data entry', 'data entry'),
)

class UserManager(BaseUserManager):
    """Define a model manager for User model with email as the unique identifier."""
    
    use_in_migrations = True

    def _create_user(self, username, email, password, **extra_fields):
        """Create and save a User with the given email and password."""
        if not username:
            raise ValueError(_('The Username must be set'))
        if not email:
            raise ValueError(_('The Email must be set'))
        
        email = self.normalize_email(email)
        user = self.model(username=username, email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_user(self, username, email, password=None, **extra_fields):
        """Create and save a regular User with the given email and password."""
        extra_fields.setdefault('is_staff', False)
        extra_fields.setdefault('is_superuser', False)
        extra_fields.setdefault('is_active', False)  # Default to inactive as per your model
        return self._create_user(username, email, password, **extra_fields)

    def create_superuser(self, username, email, password, **extra_fields):
        """Create and save a SuperUser with the given email and password."""
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)  # Superusers should be active
        extra_fields.setdefault('role', 'admin')  # Set default role for superuser

        if extra_fields.get('is_staff') is not True:
            raise ValueError(_('Superuser must have is_staff=True.'))
        if extra_fields.get('is_superuser') is not True:
            raise ValueError(_('Superuser must have is_superuser=True.'))

        return self._create_user(username, email, password, **extra_fields)
    

def user_image_upload_path(instance, filename):

    return f'Users_Images/{instance.username}/{filename}'

class User(AbstractUser):

    def random_serial_number():
        return ''.join(random.choices(string.digits, k=8))
            
    
    serial_number =  models.CharField(_("serial number"),
        max_length=10, blank=True, editable=False, unique=True, default=random_serial_number
    )
    role = models.CharField(_("Role"), max_length=20, choices=USER_ROLE_CHOICES, null=True,blank=True)
    phone_number = models.CharField(_("Phone Number"), max_length=14,null=True,blank=True)
    image = models.ImageField(upload_to=user_image_upload_path,
                                  validators=[FileExtensionValidator(
                                      ['png', 'jpg', 'webp', 'apng', 'avif', 'jpeg']
                                      )],null=True,blank=True)
    is_active = models.BooleanField(default=True)
   
    objects = UserManager()
    
    def save(self, *args, **kwargs):
        if not self.serial_number:
            # Ensure unique serial_number
            while True:
                random_serial = self.random_serial_number()
                if not User.objects.filter(serial_number=random_serial).exists():
                    self.serial_number = random_serial
                    break

        if self.role == 'admin':
            self.is_staff = True
            self.is_superuser = True
        else:
            self.is_staff = False
            self.is_superuser = False
            
        super().save(*args, **kwargs)
    
    # groups = models.ManyToManyField(
    #     'auth.Group',
    #     verbose_name='groups',
    #     blank=True,
    #     help_text='The groups this user belongs to.',
    #     related_name="accounts_user_set",  # Add this
    #     related_query_name="accounts_user",
    # )
    # user_permissions = models.ManyToManyField(
    #     'auth.Permission',
    #     verbose_name='user permissions',
    #     blank=True,
    #     help_text='Specific permissions for this user.',
    #     related_name="accounts_user_set",  # Add this
    #     related_query_name="accounts_user",
    # )

    @property
    def image_URL(self):
        if self.image:
            try:
                return self.image.url
            except:
                pass
        return static('dashboard/images/user/defualt_user.png')
    
        