"""Register the Note model with the Django admin site."""

from django.contrib import admin
from .models import Note

admin.site.register(Note)
