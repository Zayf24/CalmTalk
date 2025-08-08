"""
URL configuration for Test_1 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from users import views as users_views
from journal import views as journal_views
from blog import views as blog_views
from assessment import views as assessment_views
# from appointments import views as appointments_views
# from chats import views as chats_views    
from yoga_meditation import views as activity_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', auth_views.LoginView.as_view(template_name='users/login.html'), name='login'),
    path('logout/', users_views.custom_logout, name='logout'),
    path('register/', users_views.register, name='register'),
    path('',users_views.heropage,name='hero'),
    path('home/',users_views.homepage,name='home'),
    path('community/',users_views.community,name='community'),
    path('dashboard/',users_views.dashboard,name='dashboard'),
    path('delete_blog/<int:post_id>/',blog_views.delete_blog,name='delete_blog'),
    path('journal/',journal_views.new_entry,name='journal_entry'),
    path('journal_history/',journal_views.journal_history,name='journal_history'),
    path('journal_analysis/',journal_views.journal_analysis,name='journal_analysis'),
    path('journal/<int:entry_id>/', journal_views.journal_detail, name='journal_detail'),
    path('blog/<int:post_id>/', blog_views.blog_detail, name='blog_detail'),
    path('assessment/', assessment_views.assessment_test, name='assessment_test'),
    path('result/<str:percentage>/', assessment_views.assessment_result,name='assessment_result'),
    path('assessment_progress/', assessment_views.progress_report, name='progress_report'),
    path('results_history/', assessment_views.results_history, name='results_history'),
    path('profile/',users_views.profile,name='profile'),
    path('activity/', activity_views.activity_list, name='activity_list'),
    path('activity/<int:pk>/', activity_views.activity_detail, name='activity_detail'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
