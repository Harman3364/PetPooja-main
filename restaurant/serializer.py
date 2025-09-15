from rest_framework import serializers
from .models import OutletType, Language, Restaurant, Terminal, Counter, Floor, Table
from accounts.models import User
from orders.models import Tax
# from orders.serializer import TaxSerializerForRestaurant


# ---------------- OutletType Serializer ----------------
class OutletTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = OutletType
        fields = "__all__"


# ---------------- Language Serializer ----------------
class LanguageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Language
        fields = "__all__"


#---------------- User (Employee) Serializer ----------------
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["email", "name"]   # jo fields chahiye wahi likho
        
        


# ---------------- Restaurant Serializer ----------------

class PrefferedLanguageSerializerForRestaurant(serializers.ModelSerializer):
    class Meta:
        model = Language
        fields = ["name"]
        
class EmployeeSerializerForRestaurant(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["name","email","contact"]       
        


class RestaurantSerializerForCounter(serializers.ModelSerializer):
    class Meta:
        model = Restaurant
        fields = ["name"]

class outletTypeSerializerForRestaurant(serializers.ModelSerializer):
    class Meta:
        model = OutletType
        fields = ["title"]
class RestaurantWriteSerializer(serializers.ModelSerializer):
    outletType = serializers.PrimaryKeyRelatedField(
        queryset=OutletType.objects.all(), write_only=True
    )
    prefferedLanguage= serializers.PrimaryKeyRelatedField(
        queryset=Language.objects.all(),  write_only=True
    )
    
    class Meta:
        model = Restaurant
        fields = [
            "name", "address", "contact", "logo", "email", "GSTIN",
            "outletType", "prefferedLanguage"
        ]
        
class RestaurantReadSerializer(serializers.ModelSerializer):
    outletType = outletTypeSerializerForRestaurant()  # ya phir OutletTypeSerializer
    prefferedLanguage = PrefferedLanguageSerializerForRestaurant()  # ya phir LanguageSerializer
    employees = EmployeeSerializerForRestaurant(many=True)  # ya phir UserSerializer
    # tax = TaxSerializerForRestaurant()
    class Meta:
        model = Restaurant
        fields = [
            "id", "name", "address", "contact", "logo", "email", "GSTIN",
            "outletType", "prefferedLanguage", "employees",
        ]

# ---------------- Terminal Serializer ----------------
class TerminalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Terminal
        fields = "__all__"

class TerminalSerializerForCounter(serializers.ModelSerializer):
    class Meta:
        model = Terminal
        fields =["name"]

# ---------------- Counter Serializer ----------------

class CounterSerializerRead(serializers.ModelSerializer):
    restaurant = RestaurantSerializerForCounter()
    terminal = TerminalSerializerForCounter()
    class Meta:
        model = Counter
        fields = [ "id","restaurant", "terminal",]
        
class CounterSerializerWrite(serializers.ModelSerializer):
    class Meta:
        model = Counter
        fields = [ "id","restaurant", "terminal",]


# ---------------- Table Serializer ----------------

class TableSerializer(serializers.ModelSerializer):
    class Meta:
        model = Table
        fields = ["id", "table_number", "capacity", "is_available", "created_at", "updated_at"]
        extra_kwargs = {"id": {"read_only": True}}   


# ---------------- Floor Serializer ----------------
class FloorSerializerRead(serializers.ModelSerializer):
    restaurant = RestaurantReadSerializer()
    tables = TableSerializer(many=True, read_only=True)

    class Meta:
        model = Floor
        fields = [
            "id", "name", "floor_type", "description",
            "restaurant", "tables", "created_at", "updated_at"
        ]

        
class FloorSerializerWrite(serializers.ModelSerializer):
    tables = TableSerializer(many=True, write_only=True)  # allow input of tables

    class Meta:
        model = Floor
        fields = [
            "id", "name", "floor_type", "description",
            "restaurant", "tables", "created_at", "updated_at"
        ]
        extra_kwargs = {"id": {"read_only": True}}

    def create(self, validated_data):
        tables_data = validated_data.pop("tables", [])
        floor = Floor.objects.create(**validated_data)
        for table_data in tables_data:
            Table.objects.create(floor=floor, **table_data)
        return floor

    def update(self, instance, validated_data):
        tables_data = validated_data.pop("tables", [])
        instance.name = validated_data.get("name", instance.name)
        instance.floor_type = validated_data.get("floor_type", instance.floor_type)
        instance.description = validated_data.get("description", instance.description)
        instance.restaurant = validated_data.get("restaurant", instance.restaurant)
        instance.save()

        # optional: update tables (basic version: create new ones only)
        for table_data in tables_data:
            Table.objects.create(floor=instance, **table_data)

        return instance

