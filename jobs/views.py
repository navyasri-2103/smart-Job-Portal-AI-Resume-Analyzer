from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Job, Application
from accounts.models import UserProfile
from django.db.models import Q

# Seeker Dashboard: shows applied jobs and AI Recommended Jobs
@login_required
def seeker_dashboard_view(request):
    if request.user.role != 'seeker':
        return redirect('dashboard')
        
    profile = request.user.seeker_profile
    my_applications = request.user.job_applications.all().order_by('-applied_date')
    
    # AI Recommended Jobs based on Seeker profile skill overlap (excluding jobs already applied to)
    candidate_skills = profile.get_skills_list()
    applied_job_ids = my_applications.values_list('job_id', flat=True)
    all_jobs = Job.objects.exclude(id__in=applied_job_ids)
    recommended_jobs = []
    
    for job in all_jobs:
        job_skills = job.get_skills_list()
        # Find overlap between seeker skills and job requirements
        overlap = set(candidate_skills).intersection(set(job_skills))
        if overlap or not job_skills: # Include if matching or job requires no skill tags
            match_pct = int((len(overlap) / len(job_skills) * 100)) if job_skills else 100
            recommended_jobs.append((job, match_pct))
            
    # Sort recommended jobs by match percentage descending
    recommended_jobs.sort(key=lambda x: x[1], reverse=True)
    recommended_jobs = recommended_jobs[:5] # Show top 5 matches
    
    context = {
        'profile': profile,
        'applications': my_applications,
        'recommended_jobs': recommended_jobs,
    }
    return render(request, 'seeker/dashboard.html', context)

# Browse Jobs view with search and location filters
@login_required
def job_list_view(request):
    query = request.GET.get('q', '')
    location = request.GET.get('location', '')
    
    jobs = Job.objects.all()
    if query:
        jobs = jobs.filter(Q(title__icontains=query) | Q(description__icontains=query) | Q(skills_required__icontains=query))
    if location:
        jobs = jobs.filter(location__icontains=location)
        
    return render(request, 'seeker/job_list.html', {'jobs': jobs, 'query': query, 'location': location})

# Apply for Job: reads PDF resume text and runs AI scoring on application
@login_required
def apply_job_view(request, job_id):
    if request.user.role != 'seeker':
        return redirect('dashboard')
        
    job = get_object_or_404(Job, id=job_id)
    profile = request.user.seeker_profile
    
    # Check if user has already applied
    if Application.objects.filter(job=job, seeker=request.user).exists():
        return redirect('seeker_dashboard')
        
    # Variables for AI score
    match_score = 0
    semantic_score = 0
    skills_score = 0
    missing_skills_str = ""
    
    required_skills = job.get_skills_list()
    candidate_skills = profile.get_skills_list()
    
    # Attempt to use the parser and matcher (Day 2 AI modules)
    if profile.resume:
        try:
            from analyzer.parser import extract_text_from_pdf
            from analyzer.matcher import calculate_match_details
            
            resume_text = extract_text_from_pdf(profile.resume.path)
            match_details = calculate_match_details(
                resume_text=resume_text,
                job_description=job.description,
                required_skills=required_skills,
                candidate_skills=candidate_skills
            )
            match_score = match_details['match_score']
            semantic_score = match_details['semantic_score']
            skills_score = match_details['skill_score']
            missing_skills_str = ",".join(match_details['missing_skills'])
        except (ImportError, Exception) as e:
            # Fallback if parser isn't complete yet: match based on manual skill profiles
            overlap = set(candidate_skills).intersection(set(required_skills))
            skills_score = int((len(overlap) / len(required_skills) * 100)) if required_skills else 100
            match_score = skills_score
            missing_skills_str = ",".join(set(required_skills).difference(set(candidate_skills)))
    else:
        # Fallback if seeker has not uploaded a resume PDF
        overlap = set(candidate_skills).intersection(set(required_skills))
        skills_score = int((len(overlap) / len(required_skills) * 100)) if required_skills else 100
        match_score = skills_score
        missing_skills_str = ",".join(set(required_skills).difference(set(candidate_skills)))
        
    Application.objects.create(
        job=job,
        seeker=request.user,
        match_score=match_score,
        semantic_score=semantic_score,
        skills_score=skills_score,
        missing_skills=missing_skills_str
    )
    
    return redirect('seeker_dashboard')

# Recruiter Dashboard: lists jobs posted by the recruiter
@login_required
def recruiter_dashboard_view(request):
    if request.user.role != 'recruiter':
        return redirect('dashboard')
        
    posted_jobs = request.user.posted_jobs.all().order_by('-date_posted')
    return render(request, 'recruiter/dashboard.html', {'jobs': posted_jobs})

# Create Job: handles posting details
@login_required
def job_create_view(request):
    if request.user.role != 'recruiter':
        return redirect('dashboard')
        
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        skills_required = request.POST.get('skills_required')
        location = request.POST.get('location')
        salary_range = request.POST.get('salary_range')
        
        Job.objects.create(
            recruiter=request.user,
            title=title,
            description=description,
            skills_required=skills_required,
            location=location,
            salary_range=salary_range
        )
        return redirect('recruiter_dashboard')
        
    return render(request, 'recruiter/job_create.html')

# View Applicants: shows candidates sorted by AI Match Score
@login_required
def view_candidates_view(request, job_id):
    if request.user.role != 'recruiter':
        return redirect('dashboard')
        
    job = get_object_or_404(Job, id=job_id, recruiter=request.user)
    applications = job.applications.all().order_by('-match_score') # Sort by highest score first
    
    return render(request, 'recruiter/candidates.html', {'job': job, 'applications': applications})

# Update Candidate Status: Shortlist, Reject, Review
@login_required
def update_status_view(request, app_id, status):
    if request.user.role != 'recruiter':
        return redirect('dashboard')
        
    application = get_object_or_404(Application, id=app_id, job__recruiter=request.user)
    if status in ['review', 'shortlisted', 'rejected']:
        application.status = status
        application.save()
        
    return redirect('view_candidates', job_id=application.job.id)
