from django.urls import path
from .views import (
    NoteListCreateAPIView,
    NoteDetailAPIView,
)

urlpatterns = [

    path('notes/',NoteListCreateAPIView.as_view(),name='note_list_create'),

    path('notes/<int:note_id>/',NoteDetailAPIView.as_view(),name='note_detail'),
]
