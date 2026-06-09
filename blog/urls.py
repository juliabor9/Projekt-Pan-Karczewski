from django.urls import path

from blog import views

app_name = 'blog'

urlpatterns = [
    path('', views.NoteListView.as_view(), name='note_list'),
    path('note/<int:id>/', views.note_detail, name='note_detail'),
    path('note/add/', views.note_create, name='note_create'),
    path('note/<int:id>/edit/', views.note_edit, name='note_edit'),
]
