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
    path('update/<int:pk>', ProductUpdate.as_view(), name='product_update'),
    # Plan
    path('plan/<int:pk>', PlanDetails.as_view(), name='plan_detail'), 
    # path('plan/create/<int:pk>', PlanCreate.as_view(), name='plan_create'), 
    # Nested Plan
    path('plan/nested/<int:pk>', NestedPlansDetails.as_view(), name='nested_plan_detail'), 
    path('plan/nested/create/<int:pk>', NestedPlanCreate.as_view(), name='nested_plan_create'),
    path('plan/nested/update/<int:pk>', NestedPlanUpdate.as_view(), name='nested_plan_update'),

    # Plan History
    path('plan/history/create/<int:pk>', PlanHistoryCreate.as_view(), name='plan_history_create'),
    path('plan/history/detail/<int:pk>', PlanHistoryDetail.as_view(), name='plan_history_detail'),
    path('plan/history/nested/create/<int:pk>', NestedPlanHistoryCreate.as_view(), name='nested_plan_history_create'),
    path('plan/history/copy/<int:pk>', MainPlanCopyToHistory.as_view(), name='plan_history_copy'),
    # Active Ingredint Percentage 
    path('active/ingredint/percentage/create/<int:pk>', ActiveIngredintPercentageCreate.as_view(), name='active_ingredint_percentage_create'),
    # Agriclture Records 
    path('agriclture_records/create/<int:pk>', AgricltureRecordsCreate.as_view(), name='agriclture_records_create'),
    
    # Product Files
    path('files/create/<int:pk>', ProductFileCreate.as_view(), name='product_file_create'),
    
    # --- Product Manage ---

    # Category
    path('category/create', CategoryCreate.as_view(), name='category_create'), 

    # Active Ingredint
    path('active_ingredint/create', ActiveIngredintCreate.as_view(), name='active_ingredint_create'), 

    # Package Size 
    path('package_size/create', PackageSizeCreate.as_view(), name='package_size_create'), 

    # Delete Section
    path('delete/view', DeleteView.as_view(), name='delete_view'), 

    # Product
    path('delete/<int:pk>', product_delete, name='product_delete'),
    path('category/delete/<int:pk>', category_delete, name='category_delete'),
    path('package_size/delete/<int:pk>', package_size_delete, name='package_size_delete'),
    path('active_ingredint/delete/<int:pk>', active_ingredint_delete, name='active_ingredint_delete'),
    path('active_ingredint_percentage/delete/<int:pk>', active_ingredint_percentage_delete, name='active_ingredint_percentage_delete'),
    path('agriclture_record/delete/<int:pk>', agriclture_record_delete, name='agriclture_records_delete'),
    path('product_file/delete/<int:pk>', product_file_delete, name='product_file_delete'),
    path('nested_plan/delete/<int:pk>', nested_plan_delete, name='nested_plan_delete'),
    path('plan_history/delete/<int:pk>', plan_history_delete, name='plan_history_delete'),
    path('nested_plan_history/delete/<int:pk>', nested_plan_history_delete, name='nested_plan_history_delete'),

]
