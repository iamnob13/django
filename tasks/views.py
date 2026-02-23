from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from .models import Task
from .forms import TaskForm

@login_required
def task_list(request):
  tasks = Task.objects.filter(user=request.user)
  return render(request, 'tasks/task_list.html', {'tasks': tasks})

@login_required
def task_detail(request, id):
  task = get_object_or_404(Task, id=id, user=request.user)
  return render(request, 'tasks/task_detail.html', {'task': task})

@login_required
def task_create(request):
  if request.method == 'POST':
    form = TaskForm(request.POST)
    if form.is_valid():
      task = form.save(commit=False)
      task.user = request.user
      task.save()
      return redirect('task_list')
  else:
    form = TaskForm()
  return render(request, 'tasks/task_form.html', {'form': form})

@login_required
def delete_task(request, id):
  task = get_object_or_404(Task, id=id, user=request.user)
  if request.method == 'POST':
    task.delete()
    return redirect('task_list')
  return render(request, 'tasks/task_confirm_delete.html', {
    'task': task,
    'tasks': Task.objects.filter(user=request.user).exclude(id=task.id).order_by('-created_at')
})

@login_required
def task_update(request, pk):
  task = get_object_or_404(Task, pk=pk, user=request.user)
  if request.method == 'POST':
    form = TaskForm(request.POST, instance=task)
    if form.is_valid():
      form.save()
      return redirect('task-detail', id=task.id)
  else:
    form = TaskForm(instance=task)
  return render(request, 'tasks/task_form.html', {'form': form, 'task': task})

def mamad_view(request):
  return render(request, 'tasks/mamad.html')

def gilda_view(request):
  return render(request, 'tasks/gilda.html')