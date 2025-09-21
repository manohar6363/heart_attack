from django.db import models
from django.contrib.auth.models import User

class Prediction(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    age = models.IntegerField()
    sex = models.IntegerField()
    chest_pain_type = models.IntegerField()
    resting_bp = models.IntegerField()
    cholesterol = models.IntegerField()
    fasting_bs = models.IntegerField()
    resting_ecg = models.IntegerField()
    max_heart_rate = models.IntegerField()
    exercise_angina = models.IntegerField()
    oldpeak = models.FloatField()
    slope = models.IntegerField()
    major_vessels = models.IntegerField()
    thalassemia = models.IntegerField()
    prediction_result = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Prediction for {self.user.username} at {self.created_at}"
