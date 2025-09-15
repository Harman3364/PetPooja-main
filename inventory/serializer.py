from rest_framework import serializers
from inventory.models import( 
    IngredientType,
    Ingredient,
    Item,
    ItemIngredient,
    ItemCategory
)

from settings.models import(
    MeasurementType
)



# ---------------- IngredientType Serializer ----------------
class IngredientTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = IngredientType
        fields = "__all__"

# class IngredientTypeSerializerForIngredients(serializers.ModelSerializer):
#     class Meta:
#         model = IngredientType
#         field = []


# ---------------- Ingredient Serializer ----------------
class IngredientSerializer(serializers.ModelSerializer):
    ingredient_type = IngredientTypeSerializer(read_only=True)
    ingredient_type = serializers.PrimaryKeyRelatedField(
        queryset=IngredientType.objects.all(), write_only=True
    )

    class Meta:
        model = Ingredient
        fields = ["id", "name", "price", "expiry_date", "ingredient_type","quantity"]
        
class ItemSerializerForItemIngredient(serializers.ModelSerializer):
    class Meta:
        model = Item
        fields = ["name"]
        
class IngredientForSerializerItemIngredient(serializers.ModelSerializer):
    class Meta:
        model = Ingredient
        fields = ["name"]
        
class MeasurementTypeSerializerItemIngredient(serializers.ModelSerializer):
    class Meta:
        model = MeasurementType
        fields = ["name"]
        
class ItemIngredientWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = ItemIngredient
        fields = ["ingredient", "measurement_type", "measurement_value"]

class ItemIngredientReadSerializer(serializers.ModelSerializer):
    ingredient = IngredientForSerializerItemIngredient()
    item = ItemSerializerForItemIngredient()
    measurement_type = MeasurementTypeSerializerItemIngredient()

    class Meta:
        model = ItemIngredient
        fields = "__all__"

        
# ---------------- Items Serializer ----------------

class ItemCategorySerializerForItem(serializers.ModelSerializer):
    class Meta :
        model = ItemCategory
        fields = ["name"]
        
class ItemsSerializer(serializers.ModelSerializer):
    item_ingredients = ItemIngredientWriteSerializer(many=True, write_only=True)
    item_ingredients_detail = ItemIngredientReadSerializer(source="itemingredient_set", many=True, read_only=True)
    item_category = ItemCategorySerializerForItem()
    class Meta:
        model = Item
        fields = [ "item_category", "name", "price", "item_ingredients", "item_ingredients_detail"]

    def create(self, validated_data):
        ingredients_data = validated_data.pop("item_ingredients", [])
        item = Item.objects.create(**validated_data)
        for ingredient_data in ingredients_data:
            ItemIngredient.objects.create(item=item, **ingredient_data)
        return item

    def update(self, instance, validated_data):
        ingredients_data = validated_data.pop("item_ingredients", [])
        instance.name = validated_data.get("name", instance.name)
        instance.price = validated_data.get("price", instance.price)
        instance.item_category = validated_data.get("item_category", instance.item_category)
        instance.save()

        if ingredients_data:
            ItemIngredient.objects.filter(item=instance).delete()
            for ingredient_data in ingredients_data:
                ItemIngredient.objects.create(item=instance, **ingredient_data)

        return instance

    
# ---------------- ItemCategory Serializer ----------------

class ItemCategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = ItemCategory
        fields = ['id', 'name']

        

