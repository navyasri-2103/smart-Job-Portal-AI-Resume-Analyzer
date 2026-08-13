from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

# Job postings model
class Job(models.Model):
    recruiter = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posted_jobs')
    title = models.CharField(max_length=200)
    description = models.TextField()
    skills_required = models.TextField(help_text="Comma-separated list of required skills (e.g. Python, Django, SQL)")
    location = models.CharField(max_length=100)
    salary_range = models.CharField(max_length=100, blank=True, default="Negotiable")
    date_posted = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    # Helper to return skills as an array of lowercase strings
    def get_skills_list(self):
        if not self.skills_required:
            return []
        return [skill.strip().lower() for skill in self.skills_required.split(',') if skill.strip()]


# Job seeker applications model
class Application(models.Model):
    STATUS_CHOICES = (
        ('applied', 'Applied'),
        ('review', 'Under Review'),
        ('shortlisted', 'Shortlisted'),
        ('rejected', 'Rejected'),
    )
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='applications')
    seeker = models.ForeignKey(User, on_delete=models.CASCADE, related_name='job_applications')
    applied_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='applied')
    match_score = models.IntegerField(default=0) # AI calculated match score
    
    # AI score breakdown snapshots
    semantic_score = models.IntegerField(default=0)
    skills_score = models.IntegerField(default=0)
    missing_skills = models.TextField(blank=True, default="", help_text="Comma-separated missing skills")

    def __str__(self):
        return f"{self.seeker.username} applied to {self.job.title}"

    # Helper to return missing skills as an array
    def get_missing_skills_list(self):
        if not self.missing_skills:
            return []
        return [skill.strip() for skill in self.missing_skills.split(',') if skill.strip()]
