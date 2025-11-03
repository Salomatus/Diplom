from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Project(models.Model):
    STATUS_CHOICES = [
        ('planning', 'Планирование'),
        ('active', 'Активный'),
        ('on_hold', 'На паузе'),
        ('completed', 'Завершен'),
        ('cancelled', 'Отменен'),
    ]

    name = models.CharField(max_length=200, verbose_name='Название проекта')
    description = models.TextField(verbose_name='Описание')
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='planning',
        verbose_name='Статус'
    )
    start_date = models.DateField(verbose_name='Дата начала')
    end_date = models.DateField(null=True, blank=True, verbose_name='Дата окончания')
    manager = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='managed_projects',
        verbose_name='Менеджер проекта'
    )
    members = models.ManyToManyField(
        User,
        related_name='projects',
        verbose_name='Участники'
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Создан')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Обновлен')

    class Meta:
        verbose_name = 'Проект'
        verbose_name_plural = 'Проекты'
        ordering = ['-created_at']

    def __str__(self):
        return self.name

    def get_status_class(self):
        status_classes = {
            'planning': 'info',
            'active': 'success',
            'on_hold': 'warning',
            'completed': 'secondary',
            'cancelled': 'danger',
        }
        return status_classes.get(self.status, 'secondary')