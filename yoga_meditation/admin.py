from django.contrib import admin
from .models import ActivityType, UserSession

@admin.register(ActivityType)
class ActivityTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'activity_type', 'duration', 'difficulty')
    list_filter = ('activity_type', 'difficulty')

@admin.register(UserSession)
class UserSessionAdmin(admin.ModelAdmin):
    list_display = ('user', 'activity', 'start_time', 'duration', 'status')
    list_filter = ('status', 'activity__activity_type')