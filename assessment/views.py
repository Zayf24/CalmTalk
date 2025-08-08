from django.shortcuts import render, redirect
from .models import *
from .forms import AssessmentForm
import numpy as np
import matplotlib.pyplot as plt
from io import BytesIO
import base64
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.http import Http404
from django.contrib.auth.decorators import login_required

@login_required
def assessment_test(request):
    if request.method == 'POST':
        form = AssessmentForm(request.POST)
        if form.is_valid():
            total_score = 0
            
            for field_name, choice_id in form.cleaned_data.items():
                try:
                    choice = Choice.objects.get(id=choice_id)
                    total_score += choice.points
                except (Choice.DoesNotExist, ValueError):
                    continue

            max_score = sum(
                question.choice_set.order_by('-points').first().points 
                for question in Question.objects.all()
            )
            percentage = (total_score / max_score) * 100
            
            # Save result
            AssessmentResult.objects.create(
                user=request.user,
                score=percentage
            )
            
            return redirect('assessment_result', percentage=percentage)
    else:
        form = AssessmentForm()
    return render(request, 'assessment/assessment_test.html', {'form': form})

@login_required
def assessment_result(request, percentage):
    try:
        percentage = float(percentage)
    except ValueError:
        raise Http404("Invalid percentage format")
    if percentage < 60:
        context = {'percentage': percentage, 'show_professional': True}
    else:
        context = {'percentage': percentage, 'show_professional': False}
    return render(request, 'assessment/assessment_result.html', context)

@login_required
def progress_report(request):
    results = AssessmentResult.objects.filter(user=request.user).order_by('created_at')
    dates = [result.created_at for result in results]
    scores = [result.score for result in results]
    
    # Generate plot
    plt.figure(figsize=(10, 6))
    
    # Use the website's primary color for the graph line
    primary_color = '#5c443d'  # Website primary color
    
    plt.plot(dates, scores, marker='o', color=primary_color)  # Apply theme color
    plt.title('Mental Health Progress', fontsize=14, color=primary_color)
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Score (%)', fontsize=12)
    plt.ylim(0, 100)
    
    # Customizing the plot to match the theme
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.xticks(rotation=45)
    
    # Convert plot to base64
    buffer = BytesIO()
    plt.savefig(buffer, format='png', bbox_inches='tight')
    buffer.seek(0)
    image_png = buffer.getvalue()
    buffer.close()
    graphic = base64.b64encode(image_png)
    graphic = graphic.decode('utf-8')
    
    return render(request, 'assessment/progress_report.html', {'graphic': graphic})

@login_required
def schedule_session(request, pro_id):
    professional = Professional.objects.get(id=pro_id)
    if request.method == 'POST':
        # Add scheduling logic here
        selected_time = request.POST.get('time_slot')
        # Implement calendar integration here
        messages.success(request, "Session scheduled successfully!")
        return redirect('dashboard')
    return render(request, 'assessment/schedule_session.html', {'professional': professional})

@login_required
def results_history(request): 
        results = AssessmentResult.objects.filter(user=request.user).order_by('-created_at')
        return render(request, 'assessment/results_history.html', {'results': results})


@login_required
def professional_list(request):
    professionals = Professional.objects.all()
    return render(request, 'assessment/professional_list.html', {'professionals': professionals})

