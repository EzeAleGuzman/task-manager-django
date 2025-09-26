from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone
from datetime import timedelta
from .models import Task
from .forms import TaskForm, TaskFilterForm

def task_list(request):
    tasks = Task.objects.all()
    filter_form = TaskFilterForm(request.GET)
    
    if filter_form.is_valid():
        filter_by = filter_form.cleaned_data.get('filter_by')
        today = timezone.now().date()
        
        if filter_by == 'today':
            tasks = tasks.filter(due_date=today)
        elif filter_by == 'week':
            week_end = today + timedelta(days=7)
            tasks = tasks.filter(due_date__range=[today, week_end])
        elif filter_by == 'overdue':
            tasks = tasks.filter(due_date__lt=today, completed=False)
        elif filter_by == 'completed':
            tasks = tasks.filter(completed=True)
        elif filter_by == 'pending':
            tasks = tasks.filter(completed=False)
    
    return render(request, 'tasks/task_list.html', {
        'tasks': tasks,
        'filter_form': filter_form
    })

def add_task(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Tarea creada exitosamente!')
            return redirect('task_list')
    else:
        form = TaskForm()
    return render(request, 'tasks/add_task.html', {'form': form})

def edit_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, 'Tarea actualizada!')
            return redirect('task_list')
    else:
        form = TaskForm(instance=task)
    return render(request, 'tasks/edit_task.html', {'form': form, 'task': task})

def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    messages.success(request, 'Tarea eliminada!')
    return redirect('task_list')

def toggle_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.completed = not task.completed
    task.save()
    return redirect('task_list')
