from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from .forms import TaskForm

def index(request):
    tasks = Task.objects.all().order_by('-id')
    form = TaskForm()

    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('view')

    return render(request, 'index.html', {'form': form, 'tasks': tasks})


def update(request, pk):
    task = get_object_or_404(Task, id=pk)
    task.state = not task.state   # toggle state
    task.save()
    return redirect('view')


def delete(request, pk):
    task = get_object_or_404(Task, id=pk)
    task.delete()
    return redirect('view')
