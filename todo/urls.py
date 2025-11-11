from django.urls import path
from .views import TaskListView, TaskDeleteView, TaskCompleteView, TaskUpdateView

urlpatterns = [
    path('', TaskListView.as_view(), name='task_list'),
    path('delete/<int:pk>/', TaskDeleteView.as_view(), name='delete_task'),
    path('complete/<int:id>/', TaskCompleteView.as_view(), name='complete_task'),
    path('update/<int:pk>/', TaskUpdateView.as_view(), name='update_task'),
]
