from rest_framework import generics
from .models import MeasurementCategory, MeasurementType
from .serializer import MeasurementCategorySerializer, MeasurementTypeWriteSerializer,MeasurementTypeReadSerializer


# Category CRUD
class MeasurementCategoryListCreateView(generics.ListCreateAPIView):
    queryset = MeasurementCategory.objects.all()
    serializer_class = MeasurementCategorySerializer


class MeasurementCategoryDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = MeasurementCategory.objects.all()
    serializer_class = MeasurementCategorySerializer


# MeasurementType CRUD
class MeasurementTypeListCreateView(generics.ListCreateAPIView):
    queryset = MeasurementType.objects.all()
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return MeasurementTypeWriteSerializer
        return MeasurementTypeReadSerializer
    # serializer_class = MeasurementTypeSerializer


class MeasurementTypeDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = MeasurementType.objects.all()
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return MeasurementTypeWriteSerializer
        return MeasurementTypeReadSerializer
    # serializer_class = MeasurementTypeReadSerializer
