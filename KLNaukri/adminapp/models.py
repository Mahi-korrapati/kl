from django.db import models

class useraccount(models.Model):
    ROLE_CHOICES = [
        ('employer','Employer'),
        ('jobseeker','Job Seeker'),
    ]

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(primary_key=True)
    phone = models.CharField(max_length=20)   # ⚠ FIXED THIS
    role = models.CharField(choices=ROLE_CHOICES, max_length=10)

    def __str__(self):
        return self.first_name

class StudentFeedback(models.Model):
    student_name = models.CharField(max_length=100)
    student_email = models.EmailField()
    course_name = models.CharField(max_length=100)
    faculty_name = models.CharField(max_length=100)
    rating = models.IntegerField()
    comments = models.TextField()
    submitted = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.student_name