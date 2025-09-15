from django.db import models
from settings.models import MeasurementType

# Create your models here.
class IngredientCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class IngredientType(models.Model):
    name = models.CharField(max_length=100)

class Ingredient(models.Model):
    name = models.CharField(max_length=100)
    ingredient_category = models.ForeignKey(IngredientCategory, related_name="ingredients", on_delete=models.CASCADE,null=True)
    price = models.DecimalField(max_digits=7,decimal_places=2)
    expiry_date = models.DateField()
    ingredient_type = models.ForeignKey(IngredientType,on_delete=models.CASCADE)
    quantity = models.IntegerField(default=0)

class ItemCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class Item(models.Model):
    item_category = models.ForeignKey(ItemCategory, related_name="items", on_delete=models.CASCADE,null=True)
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=7,decimal_places=2)
    
class ItemIngredient(models.Model):
    ingredient =models.ForeignKey(Ingredient,related_name="item_ingredients",on_delete=models.CASCADE)
    item = models.ForeignKey(Item,on_delete=models.CASCADE)
    measurement_type = models.ForeignKey(MeasurementType,on_delete=models.CASCADE) 
    measurement_value = models.IntegerField()
    
    
    