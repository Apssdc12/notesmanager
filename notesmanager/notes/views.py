from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import Note
from .forms import NoteForm


# HOME / DASHBOARD
def home(request):
    notes = Note.objects.filter(
        is_archived=False,
        is_trashed=False
    )

    search = request.GET.get('search', '')
    category = request.GET.get('category', '')

    if search:
        notes = notes.filter(
            Q(title__icontains=search) |
            Q(content__icontains=search) |
            Q(tags__icontains=search)
        )

    if category:
        notes = notes.filter(category=category)

    context = {
        'notes': notes,
        'total_notes': Note.objects.filter(
            is_trashed=False,
            is_archived=False
        ).count(),
        'favourite_count': Note.objects.filter(
            is_favourite=True,
            is_trashed=False
        ).count(),
        'pinned_count': Note.objects.filter(
            is_pinned=True,
            is_trashed=False
        ).count(),
        'archived_count': Note.objects.filter(
            is_archived=True,
            is_trashed=False
        ).count(),
        'search': search,
    }

    return render(request, 'notes/home.html', context)


# ADD NOTE
def add_note(request):
    if request.method == 'POST':
        form = NoteForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = NoteForm()

    return render(
        request,
        'notes/add_note.html',
        {'form': form}
    )


# EDIT NOTE
def edit_note(request, id):
    note = get_object_or_404(Note, id=id)

    if request.method == 'POST':
        form = NoteForm(
            request.POST,
            request.FILES,
            instance=note
        )

        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = NoteForm(instance=note)

    return render(
        request,
        'notes/add_note.html',
        {'form': form, 'note': note}
    )


# DELETE NOTE
def delete_note(request, id):
    note = get_object_or_404(Note, id=id)

    if request.method == 'POST':
        note.delete()
        return redirect('home')

    return render(
        request,
        'notes/delete_note.html',
        {'note': note}
    )


# FAVOURITE NOTE
def toggle_favourite(request, id):
    note = get_object_or_404(Note, id=id)
    note.is_favourite = not note.is_favourite
    note.save()
    return redirect('home')


# PIN NOTE
def toggle_pin(request, id):
    note = get_object_or_404(Note, id=id)
    note.is_pinned = not note.is_pinned
    note.save()
    return redirect('home')


# ARCHIVE NOTE
def archive_note(request, id):
    note = get_object_or_404(Note, id=id)
    note.is_archived = True
    note.save()
    return redirect('home')


# VIEW ARCHIVED NOTES
def archived_notes(request):
    notes = Note.objects.filter(
        is_archived=True,
        is_trashed=False
    )

    return render(
        request,
        'notes/archived.html',
        {'notes': notes}
    )


# TRASH NOTE
def trash_note(request, id):
    note = get_object_or_404(Note, id=id)
    note.is_trashed = True
    note.save()
    return redirect('home')


# VIEW TRASH
def trash(request):
    notes = Note.objects.filter(is_trashed=True)

    return render(
        request,
        'notes/trash.html',
        {'notes': notes}
    )


# RESTORE NOTE
def restore_note(request, id):
    note = get_object_or_404(Note, id=id)
    note.is_trashed = False
    note.save()
    return redirect('home')


# FAVOURITE NOTES
def favourites(request):
    notes = Note.objects.filter(
        is_favourite=True,
        is_trashed=False,
        is_archived=False
    )

    return render(
        request,
        'notes/favourites.html',
        {'notes': notes}
    )


# PINNED NOTES
def pinned_notes(request):
    notes = Note.objects.filter(
        is_pinned=True,
        is_trashed=False,
        is_archived=False
    )

    return render(
        request,
        'notes/pinned.html',
        {'notes': notes}
    )