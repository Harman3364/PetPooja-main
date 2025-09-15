from django.contrib import admin
from .models import IngredientType,Ingredient,Item,ItemCategory

# Register your models here.

class IngredientTypeAdmin(admin.ModelAdmin):    
    list_display = ('id','name',)
admin.site.register(IngredientType,IngredientTypeAdmin)

class IngredientAdmin(admin.ModelAdmin):    
    list_display = ('id','name',"ingredient_type","price","quantity",)
admin.site.register(Ingredient,IngredientAdmin)

class ItemAdmin(admin.ModelAdmin):    
    list_display = ('id','name',"price","item_category",)
admin.site.register(Item,ItemAdmin)

class ItemCategoryAdmin(admin.ModelAdmin):    
    list_display = ('id','name',)
admin.site.register(ItemCategory,ItemCategoryAdmin)
