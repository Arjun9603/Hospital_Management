from rest_framework import serializers
from .models import Invoice, InvoiceItem

class InvoiceItemSerializer(serializers.ModelSerializer):
    line_total = serializers.SerializerMethodField()

    class Meta:
        model = InvoiceItem
        fields = ["id","description","quantity","unit_price","line_total"]
        read_only_fields = ["id","line_total"]

    def get_line_total(self, obj):
        return float(obj.quantity) * float(obj.unit_price)

class InvoiceSerializer(serializers.ModelSerializer):
    items = InvoiceItemSerializer(many=True)
    total_amount = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)

    class Meta:
        model = Invoice
        fields = ["id","patient","encounter","issued_at","due_at","status","total_amount","items"]
        read_only_fields = ["id","issued_at","total_amount"]

    def create(self, validated_data):
        items_data = validated_data.pop("items", [])
        invoice = Invoice.objects.create(**validated_data)
        total = 0
        for item in items_data:
            obj = InvoiceItem.objects.create(invoice=invoice, **item)
            total += obj.quantity * obj.unit_price
        invoice.total_amount = total
        invoice.save()
        return invoice

    def update(self, instance, validated_data):
        items_data = validated_data.pop("items", None)
        for attr, val in validated_data.items():
            setattr(instance, attr, val)

        if items_data is not None:
            instance.items.all().delete()
            total = 0
            for item in items_data:
                obj = InvoiceItem.objects.create(invoice=instance, **item)
                total += obj.quantity * obj.unit_price
            instance.total_amount = total

        instance.save()
        return instance
