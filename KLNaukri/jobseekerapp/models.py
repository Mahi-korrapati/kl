from django.db import models

# Create your models here.
class JobSeekerProfile(models.Model):
    name = models.CharField(max_length=100)
    qulification = models.CharField(max_length=100)
    hobbies = models.TextField()
    skills = models.TextField()
    address = models.TextField()
    profile_image = models.ImageField(upload_to='profile_photos/')
    def __str__(self):
        return self.name
