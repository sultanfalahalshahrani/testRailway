from django.test import TestCase

from .models import Note


class HomeTests(TestCase):
    def test_home_page_loads(self):
        self.assertEqual(self.client.get("/").status_code, 200)

    def test_add_note(self):
        self.client.post("/", {"text": "أول ملاحظة"})
        self.assertEqual(Note.objects.count(), 1)
