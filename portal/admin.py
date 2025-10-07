from django.contrib import admin
from .models import Job, Employer, JobSeeker, Shortlist, Interview

@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ['title', 'employer', 'location', 'last_date', 'posted_on']
    search_fields = ['title', 'description']
    list_filter = ['location', 'last_date']

@admin.register(Employer)
class EmployerAdmin(admin.ModelAdmin):
    list_display = ['user', 'company_name', 'website']

@admin.register(JobSeeker)
class JobSeekerAdmin(admin.ModelAdmin):
    list_display = ['user', 'phone', 'resume']

@admin.register(Shortlist)
class ShortlistAdmin(admin.ModelAdmin):
    list_display = ['job', 'seeker']

@admin.register(Interview)
class InterviewAdmin(admin.ModelAdmin):
    list_display = ['shortlist', 'interview_datetime']
