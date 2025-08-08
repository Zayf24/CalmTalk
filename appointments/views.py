from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Doctor, Appointment
from .forms import DoctorAvailabilityForm, AppointmentForm
from datetime import datetime, timedelta, date, time
from django.utils import timezone
from Test_1 import settings
from django.db import IntegrityError
@login_required
def doctor_list(request):
    doctors = Doctor.objects.all()
    specialization = request.GET.get('specialization', '')
    
    if specialization:
        doctors = doctors.filter(specialization__icontains=specialization)
    
    return render(request, 'appointments/doctor_list.html', {
        'doctors': doctors,
        'specializations': Doctor.objects.values_list('specialization', flat=True).distinct()
    })

@login_required
def doctor_schedule(request, doctor_id):
    doctor = get_object_or_404(Doctor, id=doctor_id)
    today = date.today()
    
    # Generate schedule for next 7 days
    schedule = {}
    for i in range(7):
        current_date = today + timedelta(days=i)
        schedule[current_date] = doctor.get_available_slots(current_date)
    
    return render(request, 'appointments/doctor_schedule.html', {
        'doctor': doctor,
        'schedule': schedule
    })

@login_required
def book_appointment(request, doctor_id):
    doctor = get_object_or_404(Doctor, id=doctor_id)
    
    if request.method == 'POST':
        date_str = request.POST.get('date')
        time_str = request.POST.get('time')
        
        try:
            # Validate and parse date
            appointment_date = date.fromisoformat(date_str.strip())
            
            # Validate and parse time
            time_obj = datetime.strptime(time_str.strip(), "%H:%M").time()
            
            # Check if slot is still available
            if not doctor.is_slot_available(appointment_date, time_str):
                messages.error(request, "This slot has already been booked")
                return redirect('doctor_schedule', doctor_id=doctor_id)
            
            # Create appointment
            appointment = Appointment.objects.create(
                patient=request.user,
                doctor=doctor,
                date=appointment_date,
                time=time_obj,
                notes=request.POST.get('notes', '')
            )
            
            # Remove slot from availability
            if not doctor.remove_slot(appointment_date, time_str):
                messages.error(request, "Failed to book the slot. Please try again.")
                return redirect('doctor_schedule', doctor_id=doctor_id)
            
            messages.success(request, "Appointment booked successfully!")
            return redirect('appointment_detail', appointment_id=appointment.id)
            
        except ValueError as e:
            messages.error(request, f"Invalid date or time format: {str(e)}")
            return redirect('doctor_schedule', doctor_id=doctor_id)
        except Exception as e:
            messages.error(request, f"Error booking appointment: {str(e)}")
            return redirect('doctor_schedule', doctor_id=doctor_id)
    
    # Handle GET requests
    date_str = request.GET.get('date')
    time_str = request.GET.get('time')
    
    try:
        # Validate GET parameters
        if not date_str or not time_str:
            raise ValueError("Date and time are required")
        
        appointment_date = date.fromisoformat(date_str)
        time_obj = datetime.strptime(time_str, "%H:%M").time()
        
    except (ValueError, TypeError) as e:
        messages.error(request, f"Invalid date or time: {str(e)}")
        return redirect('doctor_schedule', doctor_id=doctor_id)
    
    return render(request, 'appointments/book_appointment.html', {
        'doctor': doctor,
        'date': appointment_date,
        'time': time_obj
    })


@login_required
def manage_availability(request):
    if not hasattr(request.user, 'doctor'):
        return redirect('home')
    
    doctor = request.user.doctor
    
    if request.method == 'POST':
        form = DoctorAvailabilityForm(request.POST)
        if form.is_valid():
            date_obj = form.cleaned_data['date']
            start = form.cleaned_data['start_time']
            end = form.cleaned_data['end_time']
            interval = form.cleaned_data['interval']
            
            slots = []
            current = datetime.combine(date_obj, start)
            end_dt = datetime.combine(date_obj, end)
            
            while current < end_dt:
                slots.append(current.time().strftime("%H:%M"))
                current += timedelta(minutes=interval)
            
            doctor.add_availability(date_obj, slots)
            messages.success(request, "Availability updated successfully!")
            return redirect('manage_availability')
    else:
        form = DoctorAvailabilityForm()
    
    return render(request, 'appointments/manage_availability.html', {
        'form': form,
        'availability': doctor.availability
    })

@login_required
def video_call(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id)
    
    if request.user not in [appointment.patient, appointment.doctor.user]:
        return redirect('home')
    
    return render(request, 'appointments/video_call.html', {
        'appointment': appointment,
    })

def appointment_detail(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id)
    
    # Ensure only the patient or doctor can view the appointment
    if request.user not in [appointment.patient, appointment.doctor.user]:
        return redirect('home')
    
    return render(request, 'appointments/appointment_detail.html', {
        'appointment': appointment
    })

@login_required
def user_appointments(request):
    now = timezone.now()
    appointments = Appointment.objects.filter(patient=request.user)\
        .order_by('date', 'time')
    
    # Separate upcoming and past appointments
    upcoming = []
    past = []
    
    for appointment in appointments:
        if appointment.is_past:
            past.append(appointment)
        else:
            upcoming.append(appointment)
    
    return render(request, 'appointments/user_appointments.html', {
        'upcoming': upcoming,
        'past': past
    })