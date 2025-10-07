from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from .forms import (
    UserRegisterForm, SeekerRegisterForm, EmployerRegisterForm,
    JobForm, InterviewForm
)
from .models import JobSeeker, Employer, Job, Shortlist, Interview
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.http import HttpResponseForbidden
from django.contrib.auth.views import LogoutView

def register(request):
    # This view just renders the page with links to seeker/employer register
    return render(request, 'portal/register.html')

def logout_view(request):
    logout(request)
    return render(request, 'portal/logout.html')

def home(request):
    jobs = Job.objects.all().order_by('-posted_on')
    return render(request, 'portal/home.html', {'jobs': jobs})

def register_seeker(request):
    if request.method == 'POST':
        uform = UserRegisterForm(request.POST)
        sform = SeekerRegisterForm(request.POST, request.FILES)
        if uform.is_valid() and sform.is_valid():
            with transaction.atomic():
                user = uform.save()
                seeker = sform.save(commit=False)
                seeker.user = user
                seeker.save()
            login(request, user)
            return redirect('seeker_dashboard')
    else:
        uform = UserRegisterForm()
        sform = SeekerRegisterForm()
    return render(request, 'portal/jobseeker_register.html', {'uform': uform, 'sform': sform})

def register_employer(request):
    if request.method == 'POST':
        uform = UserRegisterForm(request.POST)
        eform = EmployerRegisterForm(request.POST)
        if uform.is_valid() and eform.is_valid():
            with transaction.atomic():
                user = uform.save()
                employer = eform.save(commit=False)
                employer.user = user
                employer.save()
            login(request, user)
            return redirect('employer_dashboard')
    else:
        uform = UserRegisterForm()
        eform = EmployerRegisterForm()
    return render(request, 'portal/employer_register.html', {'uform': uform, 'eform': eform})

def login_view(request):
    if request.method == 'POST':
        uname = request.POST.get('username')
        pwd = request.POST.get('password')
        user = authenticate(request, username=uname, password=pwd)
        if user:
            login(request, user)
            # redirect based on role
            if hasattr(user, 'jobseeker'):
                return redirect('seeker_dashboard')
            elif hasattr(user, 'employer'):
                return redirect('employer_dashboard')
        else:
            context = {'error': 'Invalid credentials'}
            return render(request, 'portal/login.html', context)
    return render(request, 'portal/login.html')

def logout_view(request):
    logout(request)
    return redirect('home')

@login_required
def seeker_dashboard(request):
    seeker = get_object_or_404(JobSeeker, user=request.user)
    # show jobs, shortlisted ones
    shortlisted = Shortlist.objects.filter(seeker=seeker)
    return render(request, 'portal/seeker_dashboard.html',
                  {'seeker': seeker, 'shortlisted': shortlisted})

@login_required
def employer_dashboard(request):
    employer = get_object_or_404(Employer, user=request.user)
    jobs = Job.objects.filter(employer=employer)
    return render(request, 'portal/employer_dashboard.html', {'employer': employer, 'jobs': jobs})

@login_required
def post_job(request):
    if not hasattr(request.user, 'employer'):
        return HttpResponseForbidden()
    employer = request.user.employer
    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.employer = employer
            job.save()
            return redirect('employer_dashboard')
    else:
        form = JobForm()
    return render(request, 'portal/post_job.html', {'form': form})

def job_list(request):
    jobs = Job.objects.all().order_by('-posted_on')
    return render(request, 'portal/job_list.html', {'jobs': jobs})

def job_detail(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    already_short = None
    if hasattr(request.user, 'jobseeker'):
        seeker = request.user.jobseeker
        already_short = Shortlist.objects.filter(job=job, seeker=seeker).exists()
    return render(request, 'portal/job_detail.html', {'job': job, 'already_short': already_short})

@login_required
def shortlist_job(request, job_id):
    if not hasattr(request.user, 'jobseeker'):
        return HttpResponseForbidden()
    seeker = request.user.jobseeker
    job = get_object_or_404(Job, id=job_id)
    Shortlist.objects.get_or_create(job=job, seeker=seeker)
    return redirect('seeker_dashboard')

@login_required
def schedule_interview(request, short_id):
    short = get_object_or_404(Shortlist, id=short_id)
    if request.method == 'POST':
        form = InterviewForm(request.POST)
        if form.is_valid():
            interview = form.save(commit=False)
            interview.shortlist = short
            interview.save()
            return redirect('employer_dashboard')
    else:
        form = InterviewForm()
    return render(request, 'portal/schedule_interview.html', {'form': form, 'short': short})


@login_required
def view_shortlisted_candidates(request, job_id):
    if not hasattr(request.user, 'employer'):
        return HttpResponseForbidden()
    
    job = get_object_or_404(Job, id=job_id, employer=request.user.employer)
    shortlisted = Shortlist.objects.filter(job=job)

    return render(request, 'portal/view_shortlisted.html', {
        'job': job,
        'shortlisted': shortlisted
    })
