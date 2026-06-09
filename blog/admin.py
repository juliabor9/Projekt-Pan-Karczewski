from django.contrib import admin

from blog.models import Note


@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'created', 'priority']
    list_filter = ['priority', 'created', 'author']
    search_fields = ['title', 'body']
    ordering = ['priority', '-created']
