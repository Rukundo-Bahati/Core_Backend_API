from django.contrib import admin
from .models import Agent, SystemSnapshot

# Register your models here.

admin.site.register(Agent)
admin.site.register(SystemSnapshot)
