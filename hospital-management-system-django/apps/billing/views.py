from rest_framework import viewsets, filters
from rest_framework.permissions import IsAuthenticated
from .models import Invoice
from .serializers import InvoiceSerializer

class InvoiceViewSet(viewsets.ModelViewSet):
    queryset = Invoice.objects.select_related("patient","encounter").prefetch_related("items").all().order_by("-issued_at")
    serializer_class = InvoiceSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["patient__first_name","patient__last_name","status","id"]
    ordering_fields = ["issued_at","total_amount","id"]
