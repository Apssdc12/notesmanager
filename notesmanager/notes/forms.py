from django import forms
from .models import Note


class NoteForm(forms.ModelForm):

    class Meta:
        model = Note

        fields = [
            'title',
            'content',
            'category',
            'priority',
            'tags',
            'note_color',
            'is_favourite',
            'is_pinned',
            'reminder',
            'attachment',
            'website_link',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter note title'
            }),

            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Write your thoughts here...',
                'rows': 5
            }),

            'category': forms.Select(attrs={
                'class': 'form-control'
            }),

            'priority': forms.Select(attrs={
                'class': 'form-control'
            }),

            'tags': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter tags'
            }),

            'note_color': forms.Select(attrs={
                'class': 'form-control'
            }),

            'reminder': forms.DateTimeInput(attrs={
                'class': 'form-control',
                'type': 'datetime-local'
            }),

            'attachment': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),

            'website_link': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'https://example.com'
            }),
        }

        labels = {
            'title': 'Note Title',
            'content': 'Description',
            'category': 'Choose Category',
            'priority': 'Priority Level',
            'tags': 'Note Tags',
            'note_color': 'Choose Note Colour',
            'is_favourite': '❤️ Add to Favourites',
            'is_pinned': '📌 Pin this Note',
            'reminder': '⏰ Set Reminder',
            'attachment': '📎 Upload File',
            'website_link': '🔗 Website Link',
        }