from django.urls import path
from .views import *
 

app_name = "reports"


urlpatterns = [
    # Home
    path('general/plan', general_plan_report, name='general_plan_report'),
    path('nested/plan', nested_plan_report, name='nested_plan_report'),
]
