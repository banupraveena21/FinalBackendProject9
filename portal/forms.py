from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import JobSeeker, Employer, Job, Interview

class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(required=True)
    last_name = forms.CharField(required=True)

    class Meta:
        model = User
        fields = ['username','first_name','last_name','email','password1','password2']

class SeekerRegisterForm(forms.ModelForm):
    class Meta:
        model = JobSeeker
        fields = ['resume','phone','skills']

class EmployerRegisterForm(forms.ModelForm):
    class Meta:
        model = Employer
        fields = ['company_name', 'website']

class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ['title','description','location','last_date']

class InterviewForm(forms.ModelForm):
    class Meta:
        model = Interview
        fields = ['interview_datetime']
