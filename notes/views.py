"""Views for the sticky notes app: list, view, create, update, delete."""

from django.shortcuts import render, get_object_or_404, redirect

from .models import Note
from .forms import NoteForm


def note_list(request):
    """Show all notes.

    :param request: the HTTP request
    :return: the page listing the notes
    """
    notes = Note.objects.all()

    context = {
        "notes": notes,
        "page_title": "List of Notes",
    }

    return render(request, "notes/note_list.html", context)


def note_detail(request, pk):
    """Show one note, or a 404 page if it doesn't exist.

    :param request: the HTTP request
    :param pk: the id of the note to show
    :return: the page showing the note
    """
    note = get_object_or_404(Note, pk=pk)
    return render(request, "notes/note_detail.html", {"note": note})


def note_create(request):
    """Show a blank form (GET) or save a new note (POST).

    :param request: the HTTP request
    :return: the form page, or a redirect to the note list
    """
    if request.method == "POST":
        form = NoteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("note_list")
    else:
        form = NoteForm()
    return render(request, "notes/note_form.html", {"form": form})


def note_update(request, pk):
    """Show a pre-filled form (GET) or save the changes (POST).

    :param request: the HTTP request
    :param pk: the id of the note to edit
    :return: the form page, or a redirect to the note list
    """
    note = get_object_or_404(Note, pk=pk)
    if request.method == "POST":
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            return redirect("note_list")
    else:
        form = NoteForm(instance=note)
    return render(request, "notes/note_form.html", {"form": form})


def note_delete(request, pk):
    """Delete a note, then go back to the list.

    :param request: the HTTP request
    :param pk: the id of the note to delete
    :return: a redirect to the note list
    """
    note = get_object_or_404(Note, pk=pk)
    note.delete()
    return redirect("note_list")
