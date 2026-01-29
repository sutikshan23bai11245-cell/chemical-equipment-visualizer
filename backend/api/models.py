from django.db import models
from django.contrib.auth.models import User
import json


class EquipmentDataset(models.Model):
    """Stores uploaded CSV dataset information"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    filename = models.CharField(max_length=255)
    upload_date = models.DateTimeField(auto_now_add=True)
    total_count = models.IntegerField(default=0)
    avg_flowrate = models.FloatField(null=True, blank=True)
    avg_pressure = models.FloatField(null=True, blank=True)
    avg_temperature = models.FloatField(null=True, blank=True)
    equipment_types = models.TextField(default='{}')  # Store as JSON
    csv_file = models.FileField(upload_to='uploads/', null=True, blank=True)
    
    class Meta:
        ordering = ['-upload_date']
    
    def __str__(self):
        return f"{self.filename} - {self.upload_date.strftime('%Y-%m-%d %H:%M')}"
    
    def get_equipment_types(self):
        """Parse equipment types from JSON"""
        try:
            return json.loads(self.equipment_types)
        except:
            return {}
    
    def set_equipment_types(self, types_dict):
        """Save equipment types as JSON"""
        self.equipment_types = json.dumps(types_dict)


class EquipmentItem(models.Model):
    """Stores individual equipment records"""
    dataset = models.ForeignKey(EquipmentDataset, on_delete=models.CASCADE, related_name='items')
    equipment_name = models.CharField(max_length=255)
    equipment_type = models.CharField(max_length=100)
    flowrate = models.FloatField()
    pressure = models.FloatField()
    temperature = models.FloatField()
    
    def __str__(self):
        return self.equipment_name
