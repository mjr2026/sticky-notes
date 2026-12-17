"""Unit tests for the sticky notes app: one test per use case."""

from django.test import TestCase
from .models import Note
from django.urls import reverse


class NotesTest(TestCase):
    """Test each CRUD use case from the use case diagram."""
    def setUp(self):
        """Create one note to use in every test."""
        self.note = Note.objects.create(
            title="Note 1",
            content="This is a Test Note.",
        )

    def test_read_single_note(self):
        """Read one: the detail page shows the note's title and content."""
        response = self.client.get(reverse("note_detail", args=[self.note.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Note 1")
        self.assertContains(response, "This is a Test Note.")

    def test_read_all_notes(self):
        """Read all: the list page shows every note."""
        Note.objects.create(
            title="Note 2",
            content="This is a second Test Note.",
        )
        response = self.client.get(reverse("note_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Note 1")
        self.assertContains(response, "Note 2")

    def test_create_new_note(self):
        """Create: posting the form saves a new note and redirects."""
        data = {"title": "Note 2", "content": "This is Note 2"}
        response = self.client.post(reverse("note_create"), data)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Note.objects.count(), 2)
        self.assertTrue(Note.objects.filter(title="Note 2").exists())

    def test_edit_note(self):
        """Edit: posting new data updates the note and redirects."""
        data = {"title": "Edit Test", "content": "Note to Test Edit"}
        response = self.client.post(
            reverse("note_update", args=[self.note.pk]),
            data,
        )
        self.assertEqual(response.status_code, 302)
        self.note.refresh_from_db()
        self.assertEqual(self.note.title, "Edit Test")
        self.assertEqual(self.note.content, "Note to Test Edit")
        self.assertEqual(Note.objects.count(), 1)

    def test_delete_note(self):
        """Delete: the delete URL removes the note and redirects."""
        response = self.client.get(reverse("note_delete", args=[self.note.pk]))
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Note.objects.count(), 0)
