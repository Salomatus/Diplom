from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User
from .forms import UserCreationForm, UserChangeForm


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    add_form = UserCreationForm
    form = UserChangeForm
    model = User
    related_name = 'custom_user_permissions'

    list_display = ['username', 'email', 'first_name', 'last_name', 'position', 'is_staff']
    list_filter = ['position', 'is_staff', 'is_superuser']
    fieldsets = UserAdmin.fieldsets + (
        ('Дополнительная информация', {
            'fields': ('position', 'phone', 'birth_date', 'avatar')
        }),
    )