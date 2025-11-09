from django.shortcuts import render, redirect, get_object_or_404
from .models import task as Task

# Create your views here.

def task_list(request):
    if request.method == 'POST':
        title = request.POST.get("title")
        Task.objects.create(title=title)
        return redirect('/')
    
    tasks = Task.objects.order_by('-id')
    return render(request, "todo/task_list.html", {"tasks": tasks})

def delete_task(request,id):
    t = get_object_or_404(Task, id =id)
    t.delete()
    return redirect('/')

def complete_task(request, id):
    t = get_object_or_404(Task, id=id)
    t.completed = True
    t.save()
    return redirect('/')

def update_task(request, id):
    task = get_object_or_404(Task, id=id)

    if request.method == "POST":
        task.title = request.POST['title']
        task.save()
        return redirect('/')

    return render(request, "todo/update_task.html", {'task':task})
