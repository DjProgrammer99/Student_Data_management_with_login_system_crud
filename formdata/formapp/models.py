from django.db import models

# Create your models here.

class Student(models.Model):
    Name=models.CharField(max_length=25)
    Gender=models.CharField(max_length=10)
    Contact=models.IntegerField()
    Address=models.TextField()
    
    def __str__(self):
        return self.Name
    
    class Meta:
        db_table = "Student"
    