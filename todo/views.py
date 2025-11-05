from django.shortcuts import render, redirect, get_object_or_404
from .models import task
# Create your views here.

def task_list(request):
    if request.method == 'POST':
        title = request.POST.get("title")
        task.objects.create(title=title)
        return redirect('/')
    
    tasks = task.objects.all()
    return render(request, "todo/task_list.html", {"tasks": tasks})

def delete_task(request,id):
    t = get_object_or_404(task, id =id)
    t.delete()
    return redirect('/')

def complete_task(request, id):
    t = get_object_or_404(task, id=id)
    t.completed = True
    t.save()
    return redirect('/')
