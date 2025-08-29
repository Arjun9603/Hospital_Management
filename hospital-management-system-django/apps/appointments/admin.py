from django.contrib import admin
from .models import Appointment

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("patient","doctor","scheduled_time","status","created_at")
    list_filter = ("status","scheduled_time")
    search_fields = ("patient__first_name","patient__last_name","doctor__username")
