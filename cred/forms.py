from .models import Student
from django import forms

class Studentform(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["name", "email", "age"]

