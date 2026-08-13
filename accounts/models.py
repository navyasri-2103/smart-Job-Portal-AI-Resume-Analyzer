from django.db import models
from django.contrib.auth.models import AbstractUser
from django.db.models.signals import post_save
from django.dispatch import receiver

class User(AbstractUser):
    ROLE_CHOICES = (
        ('seeker', 'Job Seeker'),
        ('recruiter', 'Recruiter'),
        ('admin', 'Admin'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='seeker')

    def is_seeker(self):
        return self.role == 'seeker' or self.is_superuser

    def is_recruiter(self):
        return self.role == 'recruiter' or self.is_superuser

    def is_admin(self):
        return self.role == 'admin' or self.is_superuser


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='seeker_profile')
    phone = models.CharField(max_length=15, blank=True, default="")
    education = models.TextField(blank=True, default="", help_text="Education history details")
    experience = models.TextField(blank=True, default="", help_text="Work experience details")
    resume = models.FileField(upload_to='resumes/', blank=True, null=True)
    extracted_skills = models.TextField(blank=True, default="", help_text="Comma-separated skills parsed from resume")
    resume_score = models.IntegerField(default=0, help_text="Calculated resume quality rating (0-100)")
    
    def __str__(self):
        return f"{self.user.username}'s Seeker Profile"

    def get_skills_list(self):
        if not self.extracted_skills:
            return []
        return [skill.strip() for skill in self.extracted_skills.split(',') if skill.strip()]


class RecruiterProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='recruiter_profile')
    company_name = models.CharField(max_length=100, default="")
    company_website = models.URLField(blank=True, default="")
    company_description = models.TextField(blank=True, default="")

    def __str__(self):
        return f"{self.company_name or self.user.username} Recruiter Profile"


# Django signals to automatically create profiles when a User is created
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        if instance.is_superuser or instance.role == 'admin':
            UserProfile.objects.get_or_create(user=instance)
            RecruiterProfile.objects.get_or_create(user=instance, defaults={'company_name': "Admin Operations"})
        elif instance.role == 'seeker':
            UserProfile.objects.get_or_create(user=instance)
        elif instance.role == 'recruiter':
            RecruiterProfile.objects.get_or_create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    if instance.role == 'seeker' and hasattr(instance, 'seeker_profile'):
        instance.seeker_profile.save()
    elif instance.role == 'recruiter' and hasattr(instance, 'recruiter_profile'):
        instance.recruiter_profile.save()
