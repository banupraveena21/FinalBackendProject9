from django.db import models
from django.contrib.auth.models import User

# Extend User with profile roles
class JobSeeker(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    resume = models.FileField(upload_to='resumes/')
    # additional fields like phone, address, skills etc.
    phone = models.CharField(max_length=20, blank=True)
    skills = models.TextField(blank=True)

    def __str__(self):
        return self.user.username

class Employer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    company_name = models.CharField(max_length=255)
    website = models.URLField(blank=True)

    def __str__(self):
        return self.company_name

class Job(models.Model):
    employer = models.ForeignKey(Employer, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    description = models.TextField()
    location = models.CharField(max_length=255)
    posted_on = models.DateTimeField(auto_now_add=True)
    last_date = models.DateField()

    def __str__(self):
        return self.title

class Shortlist(models.Model):
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    seeker = models.ForeignKey(JobSeeker, on_delete=models.CASCADE)
    shortlisted_on = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('job', 'seeker')

    def __str__(self):
        return f"{self.seeker.user.username} shortlisted for {self.job.title}"

class Interview(models.Model):
    shortlist = models.OneToOneField(Shortlist, on_delete=models.CASCADE)
    interview_datetime = models.DateTimeField()

    def __str__(self):
        return f"Interview: {self.shortlist.seeker.user.username} for {self.shortlist.job.title}"
