from django.contrib import admin
from .models import EquipmentDataset, EquipmentItem


@admin.register(EquipmentDataset)
class EquipmentDatasetAdmin(admin.ModelAdmin):
    list_display = ['filename', 'upload_date', 'total_count', 'avg_flowrate', 'avg_pressure', 'avg_temperature']
    list_filter = ['upload_date']
    search_fields = ['filename']


@admin.register(EquipmentItem)
class EquipmentItemAdmin(admin.ModelAdmin):
    list_display = ['equipment_name', 'equipment_type', 'flowrate', 'pressure', 'temperature', 'dataset']
    list_filter = ['equipment_type', 'dataset']
    search_fields = ['equipment_name']
