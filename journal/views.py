from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from .models import JournalEntry, Mood
from .forms import JournalEntryForm
from django.contrib.auth import logout
import matplotlib.pyplot as plt
import numpy as np
import io
import base64

@login_required
def new_entry(request):
    moods=Mood.objects.all()
    if request.method == 'POST':
        form = JournalEntryForm(request.POST)
        if form.is_valid():
            entry = form.save(commit=False)
            entry.user = request.user
            entry.save()
            return redirect('journal_history')
    else:
        form = JournalEntryForm()
    return render(request, 'journal/new_entry.html', {'form': form, 'moods': moods})

@login_required
def journal_history(request):
    entries = JournalEntry.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'journal/journal_history.html', {'entries': entries})

@login_required
def journal_analysis(request):
    mood_data = JournalEntry.objects.filter(user=request.user).values('mood__name', 'mood__color').annotate(count=Count('mood'))
    
    # Extract data for plotting
    moods = [item['mood__name'] for item in mood_data]
    counts = [item['count'] for item in mood_data]
    colors = [item['mood__color'] for item in mood_data]

    # Set website theme colors
    primary_color = '#dddbca'    # Your primary background color
    secondary_color = '#eef7ff'  # Your secondary background color
    heading_color = '#000'       # Your heading color
    text_color = '#333'          # Your text color

    # Update matplotlib rcParams for font family (if available)
    plt.rcParams['font.family'] = 'Poppins'

    # Create the plot with website theme background colors
    plt.figure(figsize=(10, 6), facecolor=primary_color)
    ax = plt.gca()
    ax.set_facecolor(secondary_color)
    
    bars = plt.bar(moods, counts, color=colors)
    plt.title('Mood Analytics', color=heading_color, fontsize=20)
    plt.xlabel('Mood', color=text_color, fontsize=14)
    plt.ylabel('Frequency', color=text_color, fontsize=14)

    # Rotate x-axis labels for better readability and set their color
    plt.xticks(rotation=45, ha='right', color=text_color)
    plt.yticks(color=text_color)

    # Add value labels on top of each bar
    for bar in bars:
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width()/2., height,
            f'{height}',
            ha='center', va='bottom', color=text_color, fontsize=12
        )

    # Adjust layout to prevent cut-off labels
    plt.tight_layout()

    # Save plot to a buffer
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png', facecolor=primary_color)
    buffer.seek(0)
    image_png = buffer.getvalue()
    buffer.close()

    # Encode the image to base64
    graphic = base64.b64encode(image_png)
    graphic = graphic.decode('utf-8')

    return render(request, 'journal/journal_analysis.html', {'graphic': graphic})

@login_required
def journal_detail(request, entry_id):
    entry = get_object_or_404(JournalEntry, id=entry_id, user=request.user)
    previous_entry = JournalEntry.objects.filter(
        user=request.user, created_at__gt=entry.created_at
    ).order_by('created_at').first()
    next_entry = JournalEntry.objects.filter(
        user=request.user, created_at__lt=entry.created_at
    ).order_by('-created_at').first()
    
    return render(request, 'journal/journal_detail.html', {
        'entry': entry,
        'previous_entry': previous_entry,
        'next_entry': next_entry,
    })
