from django.db import models
class Student(models.Model):
    name = models.CharField(max_length=100)
    roll_number = models.CharField(max_length=20 )
    maths = models.FloatField()
    science = models.FloatField()
    english = models.FloatField()
    total = models.FloatField()
    percentage = models.FloatField()
    grade = models.CharField(max_length=5)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name} (Roll: {self.roll_number}) - {self.grade}"

# Create your models here.
