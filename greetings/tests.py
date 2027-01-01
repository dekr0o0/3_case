from django.test import Client, TestCase
from django.urls import reverse

from .models import UserName


class HomeViewTests(TestCase):
    def test_home_displays_name_form(self):
        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'name="name"')
        self.assertContains(response, 'name="csrfmiddlewaretoken"')
        self.assertContains(response, ">Поздороваться</button>")
        self.assertContains(response, "/static/greetings/css/style.css")

    def test_submitting_name_displays_greeting(self):
        response = self.client.post(reverse("home"), {"name": "Анна"})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Привет, Анна!")
        self.assertTrue(UserName.objects.filter(name="Анна").exists())

    def test_blank_name_displays_validation_message(self):
        response = self.client.post(reverse("home"), {"name": "  "})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Пожалуйста, введите имя.")
        self.assertFalse(UserName.objects.exists())

    def test_missing_name_displays_validation_message(self):
        response = self.client.post(reverse("home"), {})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Пожалуйста, введите имя.")
        self.assertFalse(UserName.objects.exists())

    def test_name_longer_than_model_limit_is_rejected(self):
        response = self.client.post(reverse("home"), {"name": "А" * 256})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "не более 255 символов")
        self.assertFalse(UserName.objects.exists())

    def test_post_without_csrf_token_is_rejected(self):
        csrf_client = Client(enforce_csrf_checks=True)

        response = csrf_client.post(reverse("home"), {"name": "Анна"})

        self.assertEqual(response.status_code, 403)
        self.assertFalse(UserName.objects.exists())


class UserNameModelTests(TestCase):
    def test_name_is_stored(self):
        user_name = UserName.objects.create(name="Анна")

        self.assertEqual(UserName.objects.get(pk=user_name.pk).name, "Анна")
