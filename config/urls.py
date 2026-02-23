"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from tasks.views import task_list
from tasks.views import task_detail
from tasks.views import task_create
from tasks.views import delete_task
from tasks.views import task_update

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', task_list, name='home'),
    path('tasks/', task_list, name='task_list'),
    path('tasks/<int:id>/', task_detail, name='task-detail'),
    path('tasks/create/', task_create, name='task_create'),
    path('tasks/<int:id>/delete/', delete_task, name='delete_task'),
    path('tasks/<int:pk>/edit/', task_update, name='task_update'),
]
