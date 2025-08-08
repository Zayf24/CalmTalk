from django.db import models
from users.models import CustomUser

class Question(models.Model):
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.text

class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    text = models.CharField(max_length=200)
    points = models.IntegerField()

    def __str__(self):
        return f"{self.question.text}: {self.text} ({self.points} points)"

class AssessmentResult(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    score = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username}'s assessment result: {self.score}%"

class Professional(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    specialization = models.CharField(max_length=100)
    availability = models.JSONField()  # Stores available time slots

    def __str__(self):
        return f'{self.user.username} : {self.specialization}'