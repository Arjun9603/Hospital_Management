from rest_framework import serializers
from .models import Patient

class PatientSerializer(serializers.ModelSerializer):
    full_name = serializers.SerializerMethodField()

    class Meta:
        model = Patient
        fields = [
            "id","first_name","last_name","full_name","dob","gender","phone","email",
            "address","insurance_provider","insurance_number","created_at",
        ]
        read_only_fields = ["id","created_at","full_name"]

    def get_full_name(self, obj):
        return f"{obj.first_name} {obj.last_name}"
