from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    EquipmentDatasetViewSet,
    upload_csv,
    get_summary,
    get_dataset_detail
)

router = DefaultRouter()
router.register(r'datasets', EquipmentDatasetViewSet, basename='dataset')

urlpatterns = [
    path('', include(router.urls)),
    path('upload/', upload_csv, name='upload-csv'),
    path('summary/', get_summary, name='get-summary'),
    path('dataset/<int:dataset_id>/', get_dataset_detail, name='dataset-detail'),
]
