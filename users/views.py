from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import CustomUserCreationForm
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from blog.models import BlogPost
from blog.forms import BlogPostForm
from django.db.models import Count
from journal.models import JournalEntry, Mood
from django.contrib.auth import logout
import matplotlib.pyplot as plt
import numpy as np
import base64
from assessment.models import AssessmentResult
from io import BytesIO
from django.utils import timezone
from appointments.models import Appointment

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your account has been created! You can now log in.')
            return redirect('login')
    else:
        form = CustomUserCreationForm()
    return render(request, 'users/register.html', {'form': form})

def custom_logout(request):
    logout(request)
    return render(request, 'users/hero.html')

def heropage(request):
    return render(request,'users/hero.html')



@login_required
def dashboard(request):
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

# =============================================================================================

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
    buffer = BytesIO()
    plt.savefig(buffer, format='png', facecolor=primary_color)
    buffer.seek(0)
    image_png = buffer.getvalue()
    buffer.close()

    # Encode the image to base64
    graphic = base64.b64encode(image_png)
    graphic = graphic.decode('utf-8')

    # ===========================================================================
    results = AssessmentResult.objects.filter(user=request.user).order_by('created_at')
    dates = [result.created_at for result in results]
    scores = [result.score for result in results]
    
    # Generate plot
    plt.figure(figsize=(10, 6))
    
    # Use the website's primary color for the graph line
    primary_color_assess = '#5c443d'  # Website primary color
    
    plt.plot(dates, scores, marker='o', color=primary_color_assess)  # Apply theme color
    plt.title('Mental Health Progress', fontsize=14, color=primary_color_assess)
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
    graphic_assess = base64.b64encode(image_png)
    graphic_assess = graphic_assess.decode('utf-8')
    return render(request,'users/dashboard.html',{'graphic': graphic,'graphic_assess': graphic_assess,'upcoming': upcoming,
        'past': past})


def community(request):
    posts = BlogPost.objects.all().order_by('-created_at')
    return render(request,'users/community.html',{'posts':posts})

@login_required
def homepage(request):
    posts = BlogPost.objects.all().order_by('-created_at')
    
    if request.method == 'POST':
        if 'post_submit' in request.POST and request.user.is_authenticated:
            post_form = BlogPostForm(request.POST)
            if post_form.is_valid():
                new_post = post_form.save(commit=False)
                new_post.author = request.user
                new_post.save()
                messages.success(request, "Post created successfully!")
                return redirect('home')
    
    return render(request, 'users/home.html', {'posts': posts})

def profile(request):
    posts = BlogPost.objects.filter(author=request.user).order_by('-created_at')
    return render(request,'users/profile.html',{'posts': posts})

