from django.test import TestCase
import tempfile
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import override_settings
from django.urls import reverse
from rest_framework.test import APITestCase
from accounts.models import User
from .models import School

@override_settings(MEDIA_ROOT=tempfile.mkdtemp())
class SchoolTests(APITestCase):
    def setUp(self):
        self.admin = User.objects.create_user("admin1", password="pass12345!", role="admin")
        self.user = User.objects.create_user("user1", password="pass12345!")
        self.school = School.objects.create(name="Lycée A", address="Tunis", student_count=300)

    def test_admin_can_create(self):
        self.client.force_authenticate(self.admin)
        r = self.client.post(reverse("api-school-list"),
                             {"name": "B", "address": "Sfax", "student_count": 10})
        self.assertEqual(r.status_code, 201)

    def test_admin_can_update_and_delete(self):
        self.client.force_authenticate(self.admin)
        url = reverse("api-school-detail", args=[self.school.id])
        self.assertEqual(self.client.patch(url, {"student_count": 400}).status_code, 200)
        self.assertEqual(self.client.delete(url).status_code, 204)

    def test_normal_user_cannot_create(self):
        self.client.force_authenticate(self.user)
        r = self.client.post(reverse("api-school-list"),
                             {"name": "C", "address": "X", "student_count": 1})
        self.assertEqual(r.status_code, 403)

    def test_normal_user_can_list(self):
        self.client.force_authenticate(self.user)
        self.assertEqual(self.client.get(reverse("api-school-list")).status_code, 200)

    def test_anonymous_rejected(self):
        self.assertIn(self.client.get(reverse("api-school-list")).status_code, (401, 403))

    def test_upload_file(self):
        self.client.force_authenticate(self.admin)
        f = SimpleUploadedFile("doc.txt", b"hello", content_type="text/plain")
        r = self.client.post(reverse("api-school-upload", args=[self.school.id]),
                             {"file": f}, format="multipart")
        self.assertEqual(r.status_code, 201)
        self.assertEqual(self.school.documents.count(), 1)