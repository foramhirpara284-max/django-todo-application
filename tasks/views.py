from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from .models import Task
from .forms import TaskForm

# Display and Search Tasks
def task_list(request):
    query = request.GET.get('search')
    page_size = int(request.GET.get('page_size', 10))  # changed from 5 to 10, added page_size param
    tasks = Task.objects.all().order_by('-created_at')
    if query:
        tasks = tasks.filter(title__icontains=query)
    paginator = Paginator(tasks, page_size)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'tasks/task_list.html', {
        'page_obj': page_obj,
        'query': query,
        'page_size': page_size
    })

# Add Task
def add_task(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm()
    return render(request, 'tasks/task_form.html', {'form': form})

# Edit Task
def edit_task(request, id):
    task = get_object_or_404(Task, id=id)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm(instance=task)
    return render(request, 'tasks/task_form.html', {'form': form})

# Delete Task
def delete_task(request, id):
    task = get_object_or_404(Task, id=id)
    if request.method == 'POST':
        task.delete()
        return redirect('task_list')
    return render(request, 'tasks/task_confirm_delete.html', {'task': task})

# Complete Task
def complete_task(request, id):
    task = get_object_or_404(Task, id=id)
    if request.method == 'POST':
        task.completed = not task.completed
        task.save()
    return redirect('task_list')