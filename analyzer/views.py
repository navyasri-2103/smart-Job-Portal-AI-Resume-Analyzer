from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from accounts.models import User
from jobs.models import Job, Application

@login_required
def admin_dashboard_view(request):
    # Only allow platform admins or superusers
    if not request.user.is_superuser and request.user.role != 'admin':
        return redirect('dashboard')
        
    # Gather database statistics
    total_users = User.objects.count()
    total_seekers = User.objects.filter(role='seeker').count()
    total_recruiters = User.objects.filter(role='recruiter').count()
    total_jobs = Job.objects.count()
    total_applications = Application.objects.count()
    
    # Application status split
    app_applied = Application.objects.filter(status='applied').count()
    app_review = Application.objects.filter(status='review').count()
    app_shortlisted = Application.objects.filter(status='shortlisted').count()
    app_rejected = Application.objects.filter(status='rejected').count()
    
    context = {
        'total_users': total_users,
        'total_seekers': total_seekers,
        'total_recruiters': total_recruiters,
        'total_jobs': total_jobs,
        'total_applications': total_applications,
        'app_applied': app_applied,
        'app_review': app_review,
        'app_shortlisted': app_shortlisted,
        'app_rejected': app_rejected,
    }
    return render(request, 'admin_dashboard.html', context)

