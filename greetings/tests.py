from django.test import TestCase
from django.urls import reverse

from .models import UserName


class HomeViewTests(TestCase):
    def test_home_displays_name_form(self):
        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'name="name"')
        self.assertContains(response, ">Submit</button>")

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


class UserNameModelTests(TestCase):
    def test_name_is_stored(self):
        user_name = UserName.objects.create(name="Анна")

        self.assertEqual(UserName.objects.get(pk=user_name.pk).name, "Анна")
