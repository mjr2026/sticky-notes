"""Forms for creating and editing notes."""

from django import forms
from .models import Note


class NoteForm(forms.ModelForm):
    """Form built from the Note model: title and content."""

    class Meta:
        model = Note
        fields = ["title", "content"]
