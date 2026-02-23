# from django.test import TestCase
# from django.urls import reverse
# from tasks.models import Task

# class TaskViewTests(TestCase):
#     def setUp(self):
#         self.task = Task.objects.create(title="Test Task", description="Task for update/delete test")

#     def test_task_update_view_returns_200_and_changes_title(self):
#         update_url = reverse('task_update', args=[self.task.id])
#         # GET request should return 200 status
#         response = self.client.get(update_url)
#         self.assertEqual(response.status_code, 200)
#         # POST request to update title
#         response = self.client.post(update_url, {
#             'title': 'Updated Title',
#             'description': self.task.description,
#             'is_completed': self.task.is_completed,
#         }, follow=True)
#         self.assertRedirects(response, reverse('task-detail', args=[self.task.id]))
#         self.task.refresh_from_db()
#         self.assertEqual(self.task.title, 'Updated Title')

#     def test_task_delete_view_removes_task(self):
#         delete_url = reverse('delete_task', args=[self.task.id])
#         # GET returns confirmation page
#         response = self.client.get(delete_url)
#         self.assertEqual(response.status_code, 200)
#         # POST actually deletes
#         response = self.client.post(delete_url, follow=True)
#         self.assertRedirects(response, reverse('task_list'))
#         self.assertFalse(Task.objects.filter(id=self.task.id).exists())