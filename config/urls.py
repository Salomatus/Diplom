from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('users/', include('users.urls', namespace="users")),
    path('projects/', include('projects.urls', namespace="projects")),
    path('tasks/', include('tasks.urls', namespace="tasks")),
    path('accounts/', include('django.contrib.auth.urls')),
]