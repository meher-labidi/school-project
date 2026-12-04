from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase
from .models import User

class AuthTests(APITestCase):
    def test_register(self):
        r = self.client.post(reverse("api-register"),
            {"username": "a", "email": "a@a.com", "password": "StrongPass123!"})
        self.assertEqual(r.status_code, 201)
        self.assertIn("token", r.data)
        self.assertTrue(User.objects.get(username="a").check_password("StrongPass123!"))

    def test_cannot_self_assign_admin(self):
        self.client.post(reverse("api-register"),
            {"username": "b", "password": "StrongPass123!", "role": "admin"})
        self.assertEqual(User.objects.get(username="b").role, "user")

    def test_login_and_logout(self):
        User.objects.create_user("c", password="StrongPass123!")
        r = self.client.post(reverse("api-login"), {"username": "c", "password": "StrongPass123!"})
        self.assertEqual(r.status_code, 200)
        self.client.credentials(HTTP_AUTHORIZATION="Token " + r.data["token"])
        self.assertEqual(self.client.post(reverse("api-logout")).status_code, 204)

    def test_wrong_password(self):
        User.objects.create_user("d", password="StrongPass123!")
        r = self.client.post(reverse("api-login"), {"username": "d", "password": "wrong"})
        self.assertEqual(r.status_code, 400)