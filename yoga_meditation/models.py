from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone

User = get_user_model()

class ActivityType(models.Model):
    YOGA = 'YO'
    MEDITATION = 'ME'
    ACTIVITY_CHOICES = [
        (YOGA, 'Yoga'),
        (MEDITATION, 'Meditation'),
    ]
    
    name = models.CharField(max_length=100)
    activity_type = models.CharField(max_length=2, choices=ACTIVITY_CHOICES)
    description = models.TextField()
    steps = models.TextField(help_text="Step-by-step instructions (use bullet points)")
    duration = models.PositiveIntegerField(help_text="Duration in minutes")
    image = models.ImageField(upload_to='activities/', blank=True, null=True)
    video_url = models.URLField(blank=True, null=True)
    difficulty = models.CharField(max_length=50)

    def __str__(self):
        return self.name
    
    @property
    def video_id(self):
        if self.video_url:
            if 'youtube.com/watch' in self.video_url:
                return self.video_url.split('v=')[1].split('&')[0]
            if 'youtu.be' in self.video_url:
                return self.video_url.split('/')[-1].split('?')[0]
        return None

class UserSession(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    activity = models.ForeignKey(ActivityType, on_delete=models.CASCADE)
    start_time = models.DateTimeField(auto_now_add=True)
    end_time = models.DateTimeField(null=True, blank=True)
    duration = models.PositiveIntegerField(default=0)  # in seconds
    progress = models.FloatField(default=0.0)  # percentage
    status = models.CharField(max_length=20, choices=[
        ('completed', 'Completed'),
        ('abandoned', 'Abandoned')
    ])

    class Meta:
        ordering = ['-start_time']

    def save(self, *args, **kwargs):
        if self.end_time and self.start_time:
            self.duration = (self.end_time - self.start_time).total_seconds()
            self.progress = (self.duration / (self.activity.duration * 60)) * 100
        super().save(*args, **kwargs)

    def get_duration_display(self):
        minutes = self.duration // 60
        seconds = self.duration % 60
        return f"{minutes:02d}:{seconds:02d}"
    
    def get_progress_percentage(self):
        total_seconds = self.activity.duration * 60
        return round((self.duration / total_seconds) * 100, 1)