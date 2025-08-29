from django.contrib import admin
from .models import Encounter

@admin.register(Encounter)
class EncounterAdmin(admin.ModelAdmin):
    list_display = ("patient","doctor","date")
    list_filter = ("date",)
    search_fields = ("patient__first_name","patient__last_name","doctor__username","diagnosis")
