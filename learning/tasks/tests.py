from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from .models import Category, Tag, Task


class CategoryModelTests(TestCase):
    """Тесты для модели Category"""

    def setUp(self):
        self.category = Category.objects.create(
            name="Work",
            slug="work"
        )

    def test_category_creation(self):
        """Тест создания категории"""
        self.assertEqual(self.category.name, "Work")
        self.assertEqual(str(self.category), "Work")

    def test_category_slug_generation(self):
        """Тест slug генерации"""
        self.assertEqual(self.category.slug, "work")


class TagModelTests(TestCase):
    """Тесты для модели Tag"""

    def setUp(self):
        self.tag = Tag.objects.create(name="Important")

    def test_tag_creation(self):
        """Тест создания тега"""
        self.assertEqual(self.tag.name, "Important")
        self.assertEqual(str(self.tag), "Important")

    def test_tag_uniqueness(self):
        """Тест уникальности названия тега"""
        with self.assertRaises(Exception):
            Tag.objects.create(name="Important")


class TaskModelTests(TestCase):
    """Тесты для модели Task"""

    def setUp(self):
        self.category = Category.objects.create(
            name="Personal",
            slug="personal"
        )
        self.tag = Tag.objects.create(name="Urgent")
        self.task = Task.objects.create(
            title="Test Task",
            description="Test Description",
            status="pending",
            category=self.category
        )
        self.task.tags.add(self.tag)

    def test_task_creation(self):
        """Тест создания задачи"""
        self.assertEqual(self.task.title, "Test Task")
        self.assertEqual(self.task.status, "pending")
        self.assertEqual(str(self.task), "Test Task")

    def test_task_relationships(self):
        """Тест отношений модели Task"""
        self.assertEqual(self.task.category, self.category)
        self.assertIn(self.tag, self.task.tags.all())

    def test_task_status_choices(self):
        """Тест доступных статусов"""
        statuses = [choice[0] for choice in Task.Status.choices]
        self.assertIn("pending", statuses)
        self.assertIn("in_progress", statuses)
        self.assertIn("done", statuses)

    def test_task_updated_at(self):
        """Тест поля updated_at"""
        self.assertIsNotNone(self.task.updated_at)
        # Проверяем что оба поля есть и близки по времени (в пределах 1 секунды)
        time_diff = abs((self.task.updated_at - self.task.created_at).total_seconds())
        self.assertLess(time_diff, 1)


class CategoryAPITests(APITestCase):
    """Тесты для API категорий"""

    def setUp(self):
        self.client = APIClient()
        self.category_data = {
            "name": "Work",
            "slug": "work"
        }
        self.category = Category.objects.create(**self.category_data)

    def test_category_list(self):
        """Тест получения списка категорий"""
        response = self.client.get(reverse("category-list"))
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_category_create(self):
        """Тест создания категории через API"""
        data = {"name": "Personal", "slug": "personal"}
        response = self.client.post(reverse("category-list"), data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Category.objects.count(), 2)

    def test_category_retrieve(self):
        """Тест получения деталей категории"""
        response = self.client.get(reverse("category-detail", kwargs={"pk": self.category.id}))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], "Work")

    def test_category_update(self):
        """Тест обновления категории"""
        data = {"name": "Updated Work", "slug": "updated-work"}
        response = self.client.put(
            reverse("category-detail", kwargs={"pk": self.category.id}),
            data,
            format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.category.refresh_from_db()
        self.assertEqual(self.category.name, "Updated Work")

    def test_category_delete(self):
        """Тест удаления категории"""
        response = self.client.delete(reverse("category-detail", kwargs={"pk": self.category.id}))
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Category.objects.count(), 0)


class TagAPITests(APITestCase):
    """Тесты для API тегов"""

    def setUp(self):
        self.client = APIClient()
        self.tag = Tag.objects.create(name="Important")

    def test_tag_list(self):
        """Тест получения списка тегов"""
        response = self.client.get(reverse("tag-list"))
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_tag_create(self):
        """Тест создания тега через API"""
        data = {"name": "Urgent"}
        response = self.client.post(reverse("tag-list"), data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_tag_retrieve(self):
        """Тест получения деталей тега"""
        response = self.client.get(reverse("tag-detail", kwargs={"pk": self.tag.id}))
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_tag_update(self):
        """Тест обновления тега"""
        data = {"name": "Not Important"}
        response = self.client.put(
            reverse("tag-detail", kwargs={"pk": self.tag.id}),
            data,
            format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_tag_delete(self):
        """Тест удаления тега"""
        response = self.client.delete(reverse("tag-detail", kwargs={"pk": self.tag.id}))
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)


class TaskAPITests(APITestCase):
    """Тесты для API задач"""

    def setUp(self):
        self.client = APIClient()
        self.category = Category.objects.create(name="Work", slug="work")
        self.tag = Tag.objects.create(name="Important")
        self.task = Task.objects.create(
            title="Test Task",
            description="Description",
            status="pending",
            category=self.category
        )
        self.task.tags.add(self.tag)

    def test_task_list(self):
        """Тест получения списка задач"""
        response = self.client.get(reverse("task-list"))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_task_create(self):
        """Тест создания задачи"""
        data = {
            "title": "New Task",
            "description": "New Description",
            "status": "in_progress",
            "category_id": self.category.id,
            "tag_ids": [self.tag.id]
        }
        response = self.client.post(reverse("task-list"), data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Task.objects.count(), 2)

    def test_task_retrieve(self):
        """Тест получения деталей задачи"""
        response = self.client.get(reverse("task-detail", kwargs={"pk": self.task.id}))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["title"], "Test Task")

    def test_task_update(self):
        """Тест обновления задачи"""
        data = {
            "title": "Updated Task",
            "status": "done"
        }
        response = self.client.patch(
            reverse("task-detail", kwargs={"pk": self.task.id}),
            data,
            format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_task_delete(self):
        """Тест удаления задачи"""
        response = self.client.delete(reverse("task-detail", kwargs={"pk": self.task.id}))
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Task.objects.count(), 0)

    def test_task_filter_by_status(self):
        """Тест фильтрации по статусу"""
        response = self.client.get(f"{reverse('task-list')}?status=pending")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_task_filter_by_category(self):
        """Тест фильтрации по категории"""
        response = self.client.get(f"{reverse('task-list')}?category={self.category.id}")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_task_search(self):
        """Тест поиска по названию"""
        response = self.client.get(f"{reverse('task-list')}?search=Test")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_task_ordering(self):
        """Тест сортировки"""
        response = self.client.get(f"{reverse('task-list')}?ordering=-created_at")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_task_list_serializer_fields(self):
        """Тест, что список возвращает нужные поля"""
        response = self.client.get(reverse("task-list"))
        self.assertIn("id", response.data[0])
        self.assertIn("title", response.data[0])
        self.assertIn("status", response.data[0])
        self.assertIn("created_at", response.data[0])
        self.assertIn("updated_at", response.data[0])

    def test_task_detail_serializer_fields(self):
        """Тест, что детали возвращают полные данные"""
        response = self.client.get(reverse("task-detail", kwargs={"pk": self.task.id}))
        self.assertIn("id", response.data)
        self.assertIn("title", response.data)
        self.assertIn("description", response.data)
        self.assertIn("category", response.data)
        self.assertIn("tags", response.data)
