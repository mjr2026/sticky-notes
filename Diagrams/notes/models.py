"""Database model for the sticky notes app."""

from django.db import models


class Note(models.Model):
    """A sticky note with a title and some content."""

    title = models.CharField(max_length=255)
    content = models.TextField()

    class Meta:
        """Show the newest notes first."""

        ordering = ["-id"]

    def __str__(self):
        """Show the note's title (e.g. in the admin)."""
        return self.title
