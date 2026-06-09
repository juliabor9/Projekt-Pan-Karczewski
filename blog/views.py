from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView

from blog.forms import NoteForm
from blog.models import Note


class NoteListView(ListView):
    queryset = Note.objects.all()
    context_object_name = 'notes'
    paginate_by = 4
    template_name = 'blog/note/list.html'


def note_detail(request, id):
    note = get_object_or_404(Note, id=id)

    return render(request,
                  'blog/note/detail.html',
                  {'note': note})


def note_create(request):
    if not request.user.is_authenticated:
        return redirect('/admin/login/')

    if request.method == 'POST':
        form = NoteForm(request.POST)

        if form.is_valid():
            note = form.save(commit=False)
            note.author = request.user
            note.save()

            return redirect(note.get_absolute_url())

    else:
        form = NoteForm()

    return render(request,
                  'blog/note/create.html',
                  {'form': form})


def note_edit(request, id):
    note = get_object_or_404(Note, id=id)

    if request.method == 'POST':
        form = NoteForm(request.POST, instance=note)

        if form.is_valid():
            form.save()
            return redirect(note.get_absolute_url())

    else:
        form = NoteForm(instance=note)

    return render(request,
                  'blog/note/edit.html',
                  {'form': form,
                   'note': note})
