from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.utils import timezone
from .models import ActivityType, UserSession

@login_required
def activity_list(request):
    activities = ActivityType.objects.all()
    return render(request, 'yoga_meditation/activity_list.html', {'activities': activities})

@login_required
def activity_detail(request, pk):
    activity = get_object_or_404(ActivityType, pk=pk)
    return render(request, 'yoga_meditation/activity_detail.html', {'activity': activity})

def start_session(request, pk):
    activity = get_object_or_404(ActivityType, pk=pk)
    # Create session without end time
    session = UserSession.objects.create(
        user=request.user,
        activity=activity,
        status='in_progress'
    )
    return redirect('session_tracking', session_id=session.id)

@login_required
def save_session(request):
    if request.method == 'POST':
        session_id = request.POST.get('session_id')
        status = request.POST.get('status')
        
        session = get_object_or_404(UserSession, id=session_id, user=request.user)
        
        if status == 'abandoned':
            session.delete()
            return JsonResponse({'status': 'deleted'})
        
        # For completed sessions
        session.end_time = timezone.now()
        session.status = status
        session.save()
        
        return JsonResponse({'status': 'success'})
    return JsonResponse({'status': 'error'})

@login_required
def session_tracking(request, session_id):
    session = get_object_or_404(UserSession, id=session_id, user=request.user)
    return render(request, 'yoga_meditation/session_tracking.html', {
        'session': session,
        'activity': session.activity
    })

@login_required
def session_history(request):
    sessions = UserSession.objects.filter(user=request.user, status='completed')
    return render(request, 'yoga_meditation/session_history.html', {'sessions': sessions})