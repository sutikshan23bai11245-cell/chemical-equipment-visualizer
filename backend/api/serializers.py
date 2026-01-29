from rest_framework import serializers
from .models import EquipmentDataset, EquipmentItem


class EquipmentItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = EquipmentItem
        fields = ['id', 'equipment_name', 'equipment_type', 'flowrate', 'pressure', 'temperature']


class EquipmentDatasetSerializer(serializers.ModelSerializer):
    items = EquipmentItemSerializer(many=True, read_only=True)
    equipment_types = serializers.SerializerMethodField()
    
    class Meta:
        model = EquipmentDataset
        fields = ['id', 'filename', 'upload_date', 'total_count', 
                  'avg_flowrate', 'avg_pressure', 'avg_temperature', 
                  'equipment_types', 'items', 'csv_file']
    
    def get_equipment_types(self, obj):
        return obj.get_equipment_types()


class DatasetSummarySerializer(serializers.ModelSerializer):
    equipment_types = serializers.SerializerMethodField()
    
    class Meta:
        model = EquipmentDataset
        fields = ['id', 'filename', 'upload_date', 'total_count', 
                  'avg_flowrate', 'avg_pressure', 'avg_temperature', 
                  'equipment_types']
    
    def get_equipment_types(self, obj):
        return obj.get_equipment_types()
