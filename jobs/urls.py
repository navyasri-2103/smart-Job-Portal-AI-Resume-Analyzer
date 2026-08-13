from django.urls import path
from . import views

urlpatterns = [
    # Seeker paths
    path('seeker-dashboard/', views.seeker_dashboard_view, name='seeker_dashboard'),
    path('browse/', views.job_list_view, name='job_list'),
    path('apply/<int:job_id>/', views.apply_job_view, name='apply_job'),
    
    # Recruiter paths
    path('recruiter-dashboard/', views.recruiter_dashboard_view, name='recruiter_dashboard'),
    path('post-job/', views.job_create_view, name='job_create'),
    path('job/<int:job_id>/applicants/', views.view_candidates_view, name='view_candidates'),
    path('application/<int:app_id>/status/<str:status>/', views.update_status_view, name='update_status'),
]
