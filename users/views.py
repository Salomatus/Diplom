from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from .models import Department

User = get_user_model()

@login_required
def user_list(request):
    users = User.objects.all().select_related('department')
    return render(request, 'users/user_list.html', {'users': users})

@login_required
def user_detail(request, user_id):
    user = get_object_or_404(User, id=user_id)
    return render(request, 'users/user_detail.html', {'user': user})

@login_required
def profile(request):
    return render(request, 'users/profile.html', {'user': request.user})

@login_required
def department_list(request):
    departments = Department.objects.prefetch_related('customuser_set').all()
    return render(request, 'users/department_list.html', {'departments': departments})