from rest_framework import serializers
from .models import Appointment

class AppointmentSerializer(serializers.ModelSerializer):
    patient_name = serializers.SerializerMethodField()
    doctor_username = serializers.SerializerMethodField()

    class Meta:
        model = Appointment
        fields = [
            "id","patient","patient_name","doctor","doctor_username",
            "scheduled_time","reason","status","created_by","created_at",
        ]
        read_only_fields = ["id","created_by","created_at","patient_name","doctor_username"]

    def get_patient_name(self, obj):
        return f"{obj.patient.first_name} {obj.patient.last_name}"

    def get_doctor_username(self, obj):
        return obj.doctor.username

    def create(self, validated_data):
        request = self.context["request"]
        validated_data["created_by"] = request.user
        return super().create(validated_data)
