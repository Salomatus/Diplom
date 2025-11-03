from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Task
from .forms import TaskForm


def home (request):
    return render(request, "home")

@login_required
def task_list(request):
    tasks = Task.objects.all()

    # Фильтрация
    status_filter = request.GET.get('status')
    priority_filter = request.GET.get('priority')

    if status_filter:
        tasks = tasks.filter(status=status_filter)
    if priority_filter:
        tasks = tasks.filter(priority=priority_filter)

    return render(request, 'tasks/task_list.html', {
        'tasks': tasks,
        'status_filter': status_filter,
        'priority_filter': priority_filter,
    })


@login_required
def task_detail(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    return render(request, 'tasks/task_detail.html', {'task': task})


@login_required
def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.created_by = request.user

            # Если проект передан в GET параметре
            project_id = request.GET.get('project')
            if project_id:
                from projects.models import Project
                try:
                    project = Project.objects.get(id=project_id)
                    task.project = project
                except Project.DoesNotExist:
                    pass

            task.save()
            messages.success(request, 'Задача успешно создана!')
            return redirect('task_list')
    else:
        form = TaskForm()

        # Предзаполнение проекта если передан в GET
        project_id = request.GET.get('project')
        if project_id:
            from projects.models import Project
            try:
                project = Project.objects.get(id=project_id)
                form.fields['project'].initial = project
            except Project.DoesNotExist:
                pass

    return render(request, 'tasks/task_form.html', {'form': form, 'title': 'Создать задачу'})


@login_required
def task_update(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    if request.user != task.created_by and not request.user.is_superuser:
        messages.error(request, 'Вы не можете редактировать эту задачу!')
        return redirect('task_list')

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, 'Задача успешно обновлена!')
            return redirect('task_detail', task_id=task.id)
    else:
        form = TaskForm(instance=task)

    return render(request, 'tasks/task_form.html', {'form': form, 'title': 'Редактировать задачу'})


@login_required
def task_delete(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    if request.user != task.created_by and not request.user.is_superuser:
        messages.error(request, 'Вы не можете удалить эту задачу!')
        return redirect('task_list')

    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Задача успешно удалена!')
        return redirect('task_list')

    return render(request, 'tasks/task_confirm_delete.html', {'task': task})