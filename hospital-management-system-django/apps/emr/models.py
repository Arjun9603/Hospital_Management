from django.conf import settings
from django.db import models
from apps.patients.models import Patient
from apps.appointments.models import Appointment

class Encounter(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name="encounters")
    doctor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="encounters")
    appointment = models.OneToOneField(Appointment, on_delete=models.SET_NULL, null=True, blank=True, related_name="encounter")
    date = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True)
    diagnosis = models.TextField(blank=True)
    vitals = models.JSONField(default=dict, blank=True)  # e.g., {"bp": "120/80", "hr": 72}
    prescriptions = models.TextField(blank=True)

    def __str__(self):
        return f"Encounter for {self.patient} on {self.date:%Y-%m-%d}"
