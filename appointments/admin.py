from django.contrib import admin
from .models import Doctor, Appointment

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('user', 'specialization', 'consultation_fee', 'experience_years')
    search_fields = ('user__first_name', 'user__last_name', 'specialization')
    list_filter = ('specialization',)

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('patient', 'doctor', 'date', 'time', 'is_confirmed')
    list_filter = ('date', 'is_confirmed')
    search_fields = ('patient__username', 'doctor__user__username')