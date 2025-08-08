from django.contrib import admin
from .models import *
# Register your models here.

admin.site.register(Question)
admin.site.register(AssessmentResult)
admin.site.register(Professional)  
admin.site.register(Choice)