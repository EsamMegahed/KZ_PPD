from django.urls import path
from .views import *
 

app_name = "product"


urlpatterns = [
    # Home
    path('', HomeView.as_view(), name='home'),
    # Product
    path('create/', ProductCreate.as_view(), name='product_create'),
    path('list', ProductList.as_view(), name='product_list'),
    path('detail/<int:pk>', ProductDetail.as_view(), name='product_detail'),
    # Plan
    path('plan/<int:pk>', PlanDetails.as_view(), name='plan_detail'), 
    path('plan/create/<int:pk>', PlanCreate.as_view(), name='plan_create'), 
    # Nested Plan
    path('plan/nested/<int:pk>', NestedPlansDetails.as_view(), name='nested_plan_detail'), 
    path('plan/nested/create/<int:pk>', NestedPlanCreate.as_view(), name='nested_plan_create'),
    path('plan/nested/update/<int:pk>', NestedPlanUpdate.as_view(), name='nested_plan_update'),

    # Plan History
    path('plan/history/create/<int:pk>', PlanHistoryCreate.as_view(), name='plan_history_create'),
]
