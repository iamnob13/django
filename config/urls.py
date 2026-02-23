from django.contrib import admin
from django.urls import path, include
from tasks.views import task_list, task_detail, task_create, delete_task, task_update, mamad_view, gilda_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', task_list, name='home'),
    path('tasks/', task_list, name='task_list'),
    path('tasks/<int:id>/', task_detail, name='task-detail'),
    path('tasks/create/', task_create, name='task_create'),
    path('tasks/<int:id>/delete/', delete_task, name='delete_task'),
    path('tasks/<int:pk>/edit/', task_update, name='task_update'),
    
    # ... بقیه پث‌ها ...
    path('accounts/', include('django.contrib.auth.urls')), # این خط جادو می‌کند!
    path('mamad/', mamad_view, name='mamad'),
    path('gilda/', gilda_view, name='gilda'),
]
