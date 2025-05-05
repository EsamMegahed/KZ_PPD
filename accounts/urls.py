from django.urls import path
from .views import *
from django.contrib.auth import views as auth_views

app_name = "accounts"


urlpatterns = [
    # LogIn
    path('login/', CustomLoginView.as_view(), name='login'),
    # Registeration
    path('register/', UserCreate.as_view(), name='register'),
    # profile
    path('profile/<int:pk>', UserProfileDetail.as_view(), name='profile'),
    path('profile/edit/<int:pk>', UserProfileEdit.as_view(), name='profile_edit'),
    # User List And Control
    path('users/', UserList.as_view(), name='users'),
    path('users/<int:pk>', UserDetailUpdate.as_view(), name='users_detail_update'),
]
