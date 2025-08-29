from rest_framework import viewsets, filters
from rest_framework.permissions import IsAuthenticated
from .models import Appointment
from .serializers import AppointmentSerializer

class AppointmentViewSet(viewsets.ModelViewSet):
    queryset = Appointment.objects.select_related("patient","doctor").all().order_by("-scheduled_time")
    serializer_class = AppointmentSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["patient__first_name","patient__last_name","doctor__username","reason"]
    ordering_fields = ["scheduled_time","created_at"]
