from django.urls import path
from .views import *
from django.contrib.auth import views as auth_views

app_name = "accounts"


urlpatterns = [
    
    path('login/', CustomLoginView.as_view(), name='login'),
    path('register/', UserCreate.as_view(), name='register'),
    path('profile/<int:pk>', UserProfileDetail.as_view(), name='profile'),
    path('profile/edit/<int:pk>', UserProfileEdit.as_view(), name='profile_edit'),
 
]
