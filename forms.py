from django import forms
from .models import Candidate, Student

class CandidateForm(forms.ModelForm):
    class Meta:
        model = Candidate
        fields = ['name', 'party', 'manifesto']

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'email']
