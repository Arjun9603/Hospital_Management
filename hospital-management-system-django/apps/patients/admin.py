from django.contrib import admin
from .models import Patient

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ("last_name", "first_name", "dob", "gender", "phone", "email", "insurance_provider")
    list_filter = ("gender", "insurance_provider")
    search_fields = ("first_name", "last_name", "email", "insurance_number")
