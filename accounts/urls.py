from django.urls import path
from .views import *


app_name = "accounts"


urlpatterns = [
    path('home/', home, name='home'),
    path('reg/', user_create, name='reg'),
 
]
