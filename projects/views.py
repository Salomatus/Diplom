from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Project
from .forms import ProjectForm


@login_required
def project_list(request):
    projects = Project.objects.all()
    return render(request, 'projects/project_list.html', {'projects': projects})


@login_required
def project_detail(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    return render(request, 'projects/project_detail.html', {'project': project})


@login_required
def project_create(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save(commit=False)
            project.manager = request.user
            project.save()
            form.save_m2m()
            messages.success(request, 'Проект успешно создан!')
            return redirect('project_list')
    else:
        form = ProjectForm()
    return render(request, 'projects/project_form.html', {'form': form, 'title': 'Создать проект'})


@login_required
def project_update(request, project_id):
    project = get_object_or_404(Project, id=project_id)

    if request.user != project.manager and not request.user.is_superuser:
        messages.error(request, 'Вы не можете редактировать этот проект!')
        return redirect('project_list')

    if request.method == 'POST':
        form = ProjectForm(request.POST, instance=project)
        if form.is_valid():
            form.save()
            messages.success(request, 'Проект успешно обновлен!')
            return redirect('project_detail', project_id=project.id)
    else:
        form = ProjectForm(instance=project)

    return render(request, 'projects/project_form.html', {'form': form, 'title': 'Редактировать проект'})


@login_required
def project_delete(request, project_id):
    project = get_object_or_404(Project, id=project_id)

    if request.user != project.manager and not request.user.is_superuser:
        messages.error(request, 'Вы не можете удалить этот проект!')
        return redirect('project_list')

    if request.method == 'POST':
        project.delete()
        messages.success(request, 'Проект успешно удален!')
        return redirect('project_list')

    return render(request, 'projects/project_confirm_delete.html', {'project': project})