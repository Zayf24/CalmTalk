from django.db import models
from users.models import CustomUser

class Mood(models.Model):
    name = models.CharField(max_length=20)
    color = models.CharField(max_length=7)  # Hex color code
    text_color = models.CharField(max_length=7, default='#000000')  # Hex color code for text
    def __str__(self):
        return self.name

class JournalEntry(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    mood = models.ForeignKey(Mood, on_delete=models.SET_NULL, null=True)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username}'s entry on {self.created_at.date()}"

