from django.urls import path
from .views import *
 

app_name = "reports"


urlpatterns = [
    # Home
    path('', product_report, name='report'),
]
