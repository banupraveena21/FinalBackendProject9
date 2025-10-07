from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.home, name='home'),
    path('accounts/login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/seeker/', views.register_seeker, name='register_seeker'),
    path('register/employer/', views.register_employer, name='register_employer'),
    path('seeker/dashboard/', views.seeker_dashboard, name='seeker_dashboard'),
    path('employer/dashboard/', views.employer_dashboard, name='employer_dashboard'),
    path('employer/post-job/', views.post_job, name='post_job'),
    path('jobs/', views.job_list, name='job_list'),
    path('jobs/<int:job_id>/', views.job_detail, name='job_detail'),
    path('jobs/<int:job_id>/shortlist/', views.shortlist_job, name='shortlist_job'),
    path('shortlist/<int:short_id>/interview/', views.schedule_interview, name='schedule_interview'),
    path('register/', views.register, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('employer/job/<int:job_id>/shortlisted/', views.view_shortlisted_candidates, name='view_shortlisted'),

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
