from rest_framework import viewsets, filters
from rest_framework.permissions import IsAuthenticated
from .models import Encounter
from .serializers import EncounterSerializer

class EncounterViewSet(viewsets.ModelViewSet):
    queryset = Encounter.objects.select_related("patient","doctor","appointment").all().order_by("-date")
    serializer_class = EncounterSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["patient__first_name","patient__last_name","doctor__username","diagnosis","notes"]
    ordering_fields = ["date"]
