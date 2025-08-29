from rest_framework import serializers
from .models import Encounter

class EncounterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Encounter
        fields = [
            "id","patient","doctor","appointment","date",
            "notes","diagnosis","vitals","prescriptions",
        ]
        read_only_fields = ["id","date"]
