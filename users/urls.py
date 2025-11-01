from django.urls import path
from . import views
from users.apps import UsersConfig

app_name = UsersConfig.name

urlpatterns = [
    path('', views.user_list, name='user_list'),
    path('<int:user_id>/', views.user_detail, name='user_detail'),
    path('profile/', views.profile, name='profile'),
    path('department/', views.department_list, name='department_list'),
]