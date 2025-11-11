from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, View
from .models import task as Task


# Show and Add Tasks in one Page
class TaskListView(CreateView, ListView):
    model = Task
    template_name = "todo/task_list.html"
    fields = ['title']
    success_url = reverse_lazy('task_list')
    context_object_name = 'tasks'
    ordering = ['-id']


# Update Task
class TaskUpdateView(UpdateView):
    model = Task
    template_name = "todo/update_task.html"
    fields = ['title']
    success_url = reverse_lazy('task_list')


# Delete Task
class TaskDeleteView(DeleteView):
    model = Task
    success_url = reverse_lazy('task_list')


# Complete Task
class TaskCompleteView(View):
    def get(self, request, id):
        t = Task.objects.get(id=id)
        t.completed = True
        t.save()
        return redirect('task_list')

