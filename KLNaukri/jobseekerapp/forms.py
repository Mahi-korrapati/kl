from django import forms
from .models import *

class JobSeekerProfileForm(forms.ModelForm):
    class Meta:
        model = JobSeekerProfile
        fields = ('name','qulification','hobbies','skills','address','profile_image')