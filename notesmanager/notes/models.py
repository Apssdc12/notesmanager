from django.db import models


class Note(models.Model):

    # Note Details
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Categories
    category = models.CharField(
    max_length=50,
    choices=[
        ('Personal', 'Personal'),
        ('Study', 'Study'),
        ('Work', 'Work'),
        ('Ideas', 'Ideas'),
        ('Important', 'Important'),
        ('Other', 'Other'),
    ],
    default='Personal'
)
    

    # Priority
    PRIORITY_CHOICES = [
        ('High', 'High'),
        ('Medium', 'Medium'),
        ('Low', 'Low'),
    ]

    priority = models.CharField(
        max_length=20,
        choices=PRIORITY_CHOICES,
        default='Medium'
    )

    # Tags
    tags = models.CharField(
        max_length=250,
        blank=True
    )

    # Favourite
    is_favourite = models.BooleanField(default=False)

    # Pin
    is_pinned = models.BooleanField(default=False)

    # Archive
    is_archived = models.BooleanField(default=False)

    # Trash
    is_trashed = models.BooleanField(default=False)

    # Note Colour
    note_color = models.CharField(
    max_length=20,
    choices=[
        ('yellow', 'Yellow'),
        ('pink', 'Pink'),
        ('blue', 'Blue'),
        ('green', 'Green'),
        ('purple', 'Purple'),
        ('orange', 'Orange'),
    ],
    default='yellow'
)
  
    # Reminder
    reminder = models.DateTimeField(
        null=True,
        blank=True
    )

    # Attachment
    attachment = models.FileField(
        upload_to='note_files/',
        blank=True,
        null=True
    )

    # Website Link
    website_link = models.URLField(
        blank=True,
        null=True
    )

    def __str__(self):
        return self.title