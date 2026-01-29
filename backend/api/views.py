from rest_framework import viewsets, status
from rest_framework.decorators import api_view, action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from django.http import FileResponse, HttpResponse
from django.db.models import Count
import pandas as pd
import io
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.units import inch

from .models import EquipmentDataset, EquipmentItem
from .serializers import (
    EquipmentDatasetSerializer, 
    EquipmentItemSerializer,
    DatasetSummarySerializer
)


class EquipmentDatasetViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing equipment datasets
    """
    queryset = EquipmentDataset.objects.all()
    serializer_class = EquipmentDatasetSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    def get_queryset(self):
        """Return last 5 datasets"""
        return EquipmentDataset.objects.all()[:5]
    
    @action(detail=True, methods=['get'])
    def generate_pdf(self, request, pk=None):
        """Generate PDF report for a dataset"""
        dataset = self.get_object()
        
        # Create PDF in memory
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=letter)
        elements = []
        styles = getSampleStyleSheet()
        
        # Title
        title = Paragraph(f"<b>Equipment Report: {dataset.filename}</b>", styles['Title'])
        elements.append(title)
        elements.append(Spacer(1, 0.3*inch))
        
        # Summary section
        summary_text = f"""
        <b>Upload Date:</b> {dataset.upload_date.strftime('%Y-%m-%d %H:%M')}<br/>
        <b>Total Equipment Count:</b> {dataset.total_count}<br/>
        <b>Average Flowrate:</b> {dataset.avg_flowrate:.2f}<br/>
        <b>Average Pressure:</b> {dataset.avg_pressure:.2f}<br/>
        <b>Average Temperature:</b> {dataset.avg_temperature:.2f}<br/>
        """
        summary = Paragraph(summary_text, styles['Normal'])
        elements.append(summary)
        elements.append(Spacer(1, 0.3*inch))
        
        # Equipment type distribution
        types_title = Paragraph("<b>Equipment Type Distribution:</b>", styles['Heading2'])
        elements.append(types_title)
        elements.append(Spacer(1, 0.1*inch))
        
        equipment_types = dataset.get_equipment_types()
        types_data = [['Equipment Type', 'Count']]
        for eq_type, count in equipment_types.items():
            types_data.append([eq_type, str(count)])
        
        types_table = Table(types_data)
        types_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        elements.append(types_table)
        elements.append(Spacer(1, 0.3*inch))
        
        # Equipment data table
        data_title = Paragraph("<b>Equipment Details:</b>", styles['Heading2'])
        elements.append(data_title)
        elements.append(Spacer(1, 0.1*inch))
        
        items = dataset.items.all()[:20]  # Limit to first 20 items
        data = [['Name', 'Type', 'Flowrate', 'Pressure', 'Temp']]
        for item in items:
            data.append([
                item.equipment_name[:20],  # Truncate long names
                item.equipment_type,
                f"{item.flowrate:.1f}",
                f"{item.pressure:.1f}",
                f"{item.temperature:.1f}"
            ])
        
        data_table = Table(data)
        data_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 8),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        elements.append(data_table)
        
        # Build PDF
        doc.build(elements)
        buffer.seek(0)
        
        # Return PDF response
        response = FileResponse(buffer, content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="{dataset.filename}_report.pdf"'
        return response


@api_view(['POST'])
def upload_csv(request):
    """
    Upload and process CSV file
    """
    if 'file' not in request.FILES:
        return Response(
            {'error': 'No file provided'}, 
            status=status.HTTP_400_BAD_REQUEST
        )
    
    csv_file = request.FILES['file']
    
    # Validate file extension
    if not csv_file.name.endswith('.csv'):
        return Response(
            {'error': 'File must be a CSV'}, 
            status=status.HTTP_400_BAD_REQUEST
        )
    
    try:
        # Read CSV with pandas
        df = pd.read_csv(csv_file)
        
        # Validate required columns
        required_columns = ['Equipment Name', 'Type', 'Flowrate', 'Pressure', 'Temperature']
        missing_columns = [col for col in required_columns if col not in df.columns]
        
        if missing_columns:
            return Response(
                {'error': f'Missing required columns: {", ".join(missing_columns)}'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Calculate statistics
        total_count = len(df)
        avg_flowrate = df['Flowrate'].mean()
        avg_pressure = df['Pressure'].mean()
        avg_temperature = df['Temperature'].mean()
        
        # Equipment type distribution
        equipment_types = df['Type'].value_counts().to_dict()
        
        # Create dataset record
        dataset = EquipmentDataset.objects.create(
            filename=csv_file.name,
            total_count=total_count,
            avg_flowrate=avg_flowrate,
            avg_pressure=avg_pressure,
            avg_temperature=avg_temperature,
            csv_file=csv_file
        )
        dataset.set_equipment_types(equipment_types)
        dataset.save()
        
        # Create equipment items
        for _, row in df.iterrows():
            EquipmentItem.objects.create(
                dataset=dataset,
                equipment_name=row['Equipment Name'],
                equipment_type=row['Type'],
                flowrate=row['Flowrate'],
                pressure=row['Pressure'],
                temperature=row['Temperature']
            )
        
        # Keep only last 5 datasets
        old_datasets = EquipmentDataset.objects.all()[5:]
        for old_dataset in old_datasets:
            old_dataset.delete()
        
        serializer = EquipmentDatasetSerializer(dataset)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
        
    except Exception as e:
        return Response(
            {'error': f'Error processing file: {str(e)}'}, 
            status=status.HTTP_400_BAD_REQUEST
        )


@api_view(['GET'])
def get_summary(request):
    """
    Get summary statistics for all datasets
    """
    datasets = EquipmentDataset.objects.all()[:5]
    serializer = DatasetSummarySerializer(datasets, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def get_dataset_detail(request, dataset_id):
    """
    Get detailed information for a specific dataset
    """
    try:
        dataset = EquipmentDataset.objects.get(id=dataset_id)
        serializer = EquipmentDatasetSerializer(dataset)
        return Response(serializer.data)
    except EquipmentDataset.DoesNotExist:
        return Response(
            {'error': 'Dataset not found'}, 
            status=status.HTTP_404_NOT_FOUND
        )
