from rest_framework import serializers
from .models import MeasurementCategory, MeasurementType


class MeasurementCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = MeasurementCategory
        fields = "__all__"

class MeasurementCategorySerializerForMeasurementType(serializers.ModelSerializer):
    class Meta:
        model = MeasurementCategory
        fields =["name"]

class MeasurementTypeWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeasurementType
        fields =["id", "name", "unit", "category"]

class MeasurementTypeReadSerializer(serializers.ModelSerializer):
    category = MeasurementCategorySerializerForMeasurementType()
    class Meta:
        model = MeasurementType
        fields = ["id", "name", "unit", "category"]
