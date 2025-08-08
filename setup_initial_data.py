#!/usr/bin/env python
"""
Setup script to initialize CalmTalk with sample data.
Run this script after migrations to populate the database with initial data.
"""

import os
import sys
import django
from datetime import date

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Test_1.settings')
django.setup()

from django.contrib.auth import get_user_model
from journal.models import Mood
from assessment.models import Question, Choice
from yoga_meditation.models import ActivityType
from appointments.models import Doctor

User = get_user_model()

def create_moods():
    """Create initial mood data"""
    moods_data = [
        {'name': 'Happy', 'color': '#FFD700', 'text_color': '#000000'},
        {'name': 'Calm', 'color': '#87CEEB', 'text_color': '#000000'},
        {'name': 'Anxious', 'color': '#FFA500', 'text_color': '#000000'},
        {'name': 'Sad', 'color': '#4682B4', 'text_color': '#FFFFFF'},
        {'name': 'Excited', 'color': '#FF69B4', 'text_color': '#000000'},
        {'name': 'Stressed', 'color': '#DC143C', 'text_color': '#FFFFFF'},
        {'name': 'Grateful', 'color': '#32CD32', 'text_color': '#000000'},
        {'name': 'Tired', 'color': '#696969', 'text_color': '#FFFFFF'},
    ]
    
    for mood_data in moods_data:
        Mood.objects.get_or_create(
            name=mood_data['name'],
            defaults=mood_data
        )
    print(f"✅ Created {len(moods_data)} mood options")

def create_assessment_questions():
    """Create sample mental health assessment questions"""
    questions_data = [
        {
            'text': 'How often do you feel overwhelmed by daily tasks?',
            'choices': [
                {'text': 'Never', 'points': 5},
                {'text': 'Rarely', 'points': 4},
                {'text': 'Sometimes', 'points': 3},
                {'text': 'Often', 'points': 2},
                {'text': 'Always', 'points': 1},
            ]
        },
        {
            'text': 'How well do you sleep at night?',
            'choices': [
                {'text': 'Very well', 'points': 5},
                {'text': 'Well', 'points': 4},
                {'text': 'Okay', 'points': 3},
                {'text': 'Poorly', 'points': 2},
                {'text': 'Very poorly', 'points': 1},
            ]
        },
        {
            'text': 'How often do you feel anxious or worried?',
            'choices': [
                {'text': 'Never', 'points': 5},
                {'text': 'Rarely', 'points': 4},
                {'text': 'Sometimes', 'points': 3},
                {'text': 'Often', 'points': 2},
                {'text': 'Always', 'points': 1},
            ]
        },
        {
            'text': 'How satisfied are you with your social relationships?',
            'choices': [
                {'text': 'Very satisfied', 'points': 5},
                {'text': 'Satisfied', 'points': 4},
                {'text': 'Neutral', 'points': 3},
                {'text': 'Dissatisfied', 'points': 2},
                {'text': 'Very dissatisfied', 'points': 1},
            ]
        },
        {
            'text': 'How often do you engage in activities you enjoy?',
            'choices': [
                {'text': 'Daily', 'points': 5},
                {'text': 'Several times a week', 'points': 4},
                {'text': 'Weekly', 'points': 3},
                {'text': 'Monthly', 'points': 2},
                {'text': 'Rarely', 'points': 1},
            ]
        }
    ]
    
    for q_data in questions_data:
        question, created = Question.objects.get_or_create(
            text=q_data['text']
        )
        if created:
            for choice_data in q_data['choices']:
                Choice.objects.create(
                    question=question,
                    text=choice_data['text'],
                    points=choice_data['points']
                )
    print(f"✅ Created {len(questions_data)} assessment questions")

def create_yoga_activities():
    """Create sample yoga and meditation activities"""
    activities_data = [
        {
            'name': 'Morning Sun Salutation',
            'activity_type': 'YO',
            'description': 'A gentle sequence of yoga poses to energize your morning',
            'steps': '• Start in Mountain Pose\n• Forward Fold\n• Half Lift\n• Plank Pose\n• Lower to ground\n• Upward Dog\n• Downward Dog\n• Return to standing',
            'duration': 15,
            'difficulty': 'Beginner',
            'video_url': 'https://www.youtube.com/watch?v=dQw4w9WgXcQ'
        },
        {
            'name': 'Mindful Breathing Meditation',
            'activity_type': 'ME',
            'description': 'A simple breathing meditation to calm your mind',
            'steps': '• Find a comfortable seated position\n• Close your eyes gently\n• Focus on your natural breath\n• Count breaths 1-10\n• When mind wanders, return to breath',
            'duration': 10,
            'difficulty': 'Beginner',
            'video_url': 'https://www.youtube.com/watch?v=dQw4w9WgXcQ'
        },
        {
            'name': 'Stress Relief Yoga Flow',
            'activity_type': 'YO',
            'description': 'A therapeutic yoga sequence to release tension',
            'steps': '• Child\'s Pose\n• Cat-Cow Stretches\n• Gentle Twists\n• Forward Folds\n• Legs Up the Wall\n• Final Relaxation',
            'duration': 25,
            'difficulty': 'Intermediate',
            'video_url': 'https://www.youtube.com/watch?v=dQw4w9WgXcQ'
        }
    ]
    
    for activity_data in activities_data:
        ActivityType.objects.get_or_create(
            name=activity_data['name'],
            defaults=activity_data
        )
    print(f"✅ Created {len(activities_data)} yoga/meditation activities")

def create_sample_doctor():
    """Create a sample doctor for testing"""
    # Create a test user for the doctor
    doctor_user, created = User.objects.get_or_create(
        username='dr.smith',
        defaults={
            'email': 'dr.smith@calmtalk.com',
            'first_name': 'Dr. Sarah',
            'last_name': 'Smith',
            'phone': '+1234567890',
            'name': 'Dr. Sarah Smith'
        }
    )
    
    if created:
        doctor_user.set_password('testpass123')
        doctor_user.save()
    
    # Create doctor profile
    doctor, created = Doctor.objects.get_or_create(
        user=doctor_user,
        defaults={
            'specialization': 'Clinical Psychologist',
            'bio': 'Dr. Sarah Smith is a licensed clinical psychologist with over 10 years of experience in treating anxiety, depression, and stress-related disorders.',
            'consultation_fee': 150.00,
            'experience_years': 10,
            'availability': {
                '2024-01-15': ['09:00', '10:00', '11:00', '14:00', '15:00'],
                '2024-01-16': ['09:00', '10:00', '11:00', '14:00', '15:00'],
                '2024-01-17': ['09:00', '10:00', '11:00', '14:00', '15:00'],
            }
        }
    )
    
    if created:
        print("✅ Created sample doctor profile")
    else:
        print("ℹ️  Sample doctor already exists")

def main():
    """Main setup function"""
    print("🚀 Setting up CalmTalk initial data...")
    
    try:
        create_moods()
        create_assessment_questions()
        create_yoga_activities()
        create_sample_doctor()
        
        print("\n🎉 Setup completed successfully!")
        print("\n📝 Next steps:")
        print("1. Create a superuser: python manage.py createsuperuser")
        print("2. Run the server: python manage.py runserver")
        print("3. Visit http://127.0.0.1:8000/ to explore the application")
        print("4. Login to admin at http://127.0.0.1:8000/admin/")
        
    except Exception as e:
        print(f"❌ Error during setup: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
