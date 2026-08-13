from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from .forms import SignUpForm, UserProfileForm, RecruiterProfileForm, LoginForm

# Homepage View
def home_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'home.html')

# Registration View
def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = SignUpForm()
    return render(request, 'register.html', {'form': form})

# Login View
def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = LoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})

# Logout View
def logout_view(request):
    logout(request)
    return redirect('home')

# Central Dashboard Router (routes user based on role)
@login_required
def dashboard_view(request):
    if request.user.role == 'seeker':
        return redirect('seeker_dashboard')
    elif request.user.role == 'recruiter':
        return redirect('recruiter_dashboard')
    elif request.user.role == 'admin':
        return redirect('admin_dashboard')
    return redirect('home')

# User Settings / Profile View
@login_required
def profile_view(request):
    user = request.user
    if user.role == 'seeker':
        profile = user.seeker_profile
        if request.method == 'POST':
            form = UserProfileForm(request.POST, request.FILES, instance=profile)
            if form.is_valid():
                saved_profile = form.save(commit=False)
                saved_profile.save()
                
                # Check if a new resume PDF is uploaded. If so, trigger AI parser.
                if 'resume' in form.changed_data and saved_profile.resume:
                    try:
                        from analyzer.parser import extract_text_from_pdf, parse_skills_from_text, calculate_resume_score
                        text = extract_text_from_pdf(saved_profile.resume.path)
                        skills = parse_skills_from_text(text)
                        score = calculate_resume_score(text, skills)
                        
                        saved_profile.extracted_skills = ",".join(skills)
                        saved_profile.resume_score = score
                        saved_profile.save()
                    except (ImportError, Exception) as e:
                        print(f"Resume parser offline: {e}")
                        
                return redirect('profile')
        else:
            form = UserProfileForm(instance=profile)
        return render(request, 'seeker/profile.html', {'form': form, 'profile': profile})
    
    elif user.role == 'recruiter':
        profile = user.recruiter_profile
        if request.method == 'POST':
            form = RecruiterProfileForm(request.POST, instance=profile)
            if form.is_valid():
                form.save()
                return redirect('profile')
        else:
            form = RecruiterProfileForm(instance=profile)
        return render(request, 'recruiter/profile.html', {'form': form, 'profile': profile})

    # Fallback redirect if user is an admin or has no role
    return redirect('dashboard')
