from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add_note, name='add_note'),
    path('edit/<int:id>/', views.edit_note, name='edit_note'),
    path('delete/<int:id>/', views.delete_note, name='delete_note'),
    path('favourites/', views.favourites, name='favourites'),
    path('favourite/<int:id>/', views.toggle_favourite, name='toggle_favourite'),
    path('pinned/', views.pinned_notes, name='pinned_notes'),
    path('pin/<int:id>/', views.toggle_pin, name='toggle_pin'),
    path('archive/<int:id>/', views.archive_note, name='archive_note'),
    path('archived/', views.archived_notes, name='archived_notes'),
    path('trash/', views.trash, name='trash'),
    path('trash/<int:id>/', views.trash_note, name='trash_note'),
    path('restore/<int:id>/', views.restore_note, name='restore_note'),
]