from django.db import models
from django.conf import settings
from django.utils import timezone
from datetime import timedelta, date, time,datetime
import uuid

class Doctor(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    specialization = models.CharField(max_length=100)
    bio = models.TextField(blank=True)
    consultation_fee = models.DecimalField(max_digits=8, decimal_places=2)
    experience_years = models.PositiveIntegerField(default=0)
    availability = models.JSONField(default=dict)  # Format: {"YYYY-MM-DD": ["HH:MM", ...]}

    def __str__(self):
        return f"Dr. {self.user.username}"

    def get_available_slots(self, date_obj):
        return self.availability.get(date_obj.isoformat(), [])

    def add_availability(self, date_obj, slots):
        self.availability[date_obj.isoformat()] = slots
        self.save()

    def remove_slot(self, date_obj, time_str):
        date_key = date_obj.isoformat()
        if date_key in self.availability:
            slots = self.availability[date_key]
            if time_str in slots:
                slots.remove(time_str)
                if not slots:
                    del self.availability[date_key]
                else:
                    self.availability[date_key] = slots
                self.save()
                return True
        return False
    
    def is_slot_available(self, date_obj, time_str):
        """Check if a specific slot is available"""
        date_key = date_obj.isoformat()
        return date_key in self.availability and time_str in self.availability[date_key]

    @property
    def is_active(self):
        """Check if current time is within 1 hour of appointment time"""
        appointment_datetime = datetime.combine(self.date, self.time)
        appointment_datetime = timezone.make_aware(appointment_datetime)
        now = timezone.now()
        return appointment_datetime <= now < (appointment_datetime + timedelta(hours=1))
    
    @property
    def is_past(self):
        """Check if appointment is more than 1 hour in the past"""
        appointment_datetime = datetime.combine(self.date, self.time)
        appointment_datetime = timezone.make_aware(appointment_datetime)
        return timezone.now() > (appointment_datetime + timedelta(hours=1))

class Appointment(models.Model):
    patient = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()
    notes = models.TextField(blank=True)
    video_call_id = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)
    is_confirmed = models.BooleanField(default=False)

    class Meta:
        unique_together = ('doctor', 'date', 'time')

    def __str__(self):
        return f"{self.date} {self.time} - {self.patient} with {self.doctor}"
    
    @property
    def is_active(self):
        """Check if current time is within the valid meeting window"""
        # Combine date and time into a timezone-aware datetime
        appointment_datetime = timezone.make_aware(
            datetime.combine(self.date, self.time))
        now = timezone.localtime(timezone.now())
        
        # Allow joining 15 minutes before and 1 hour after appointment time
        start_window = appointment_datetime - timedelta(minutes=15)
        end_window = appointment_datetime + timedelta(hours=1)
        
        return start_window <= now <= end_window

    @property
    def time_until(self):
        """Human-readable time until appointment starts"""
        appointment_datetime = timezone.make_aware(
            datetime.combine(self.date, self.time))
        now = timezone.localtime(timezone.now())
        
        if now < appointment_datetime:
            delta = appointment_datetime - now
            days = delta.days
            hours, remainder = divmod(delta.seconds, 3600)
            minutes = remainder // 60

            if days > 0:
                return f"in {days}d {hours}h {minutes}m"
            else:
                return f"in {hours}h {minutes}m"
        return "Meeting time arrived"

    @property
    def is_past(self):
        """Check if the appointment time has passed (more than 15 minutes ago)."""
        appointment_datetime = datetime.combine(self.date, self.time)
        appointment_datetime = timezone.make_aware(appointment_datetime)
        return timezone.now() > (appointment_datetime + timedelta(minutes=15))