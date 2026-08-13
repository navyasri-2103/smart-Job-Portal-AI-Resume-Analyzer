from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, UserProfile, RecruiterProfile

class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Role Settings', {'fields': ('role',)}),
    )
    list_display = ['username', 'email', 'role', 'is_staff']

admin.site.register(User, CustomUserAdmin)
admin.site.register(UserProfile)
admin.site.register(RecruiterProfile)

