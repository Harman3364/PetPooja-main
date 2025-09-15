from django.urls import path
from .views import (
    IngredientTypeListCreateView, IngredientTypeDetailView,
    IngredientListCreateView, IngredientDetailView,
    ItemsListCreateView, ItemsDetailView,
    ItemIngredientListCreateView, ItemIngredientDetailView,
    ItemCategoryListCreateView, ItemCategoryDetailView
)

urlpatterns = [
    
    # IngredientType
    path("ingredient-types/", IngredientTypeListCreateView.as_view(), name="ingredienttype-list"),
    path("ingredient-types/<int:pk>/", IngredientTypeDetailView.as_view(), name="ingredienttype-detail"),

    # Ingredient
    path("ingredients/", IngredientListCreateView.as_view(), name="ingredient-list"),
    path("ingredients/<int:pk>/", IngredientDetailView.as_view(), name="ingredient-detail"),

    # Items
    path("items/", ItemsListCreateView.as_view(), name="items-list"),
    path("items/<int:pk>/", ItemsDetailView.as_view(), name="items-detail"),
    
    # Item Ingredient
    path("item-ingredients/", ItemIngredientListCreateView.as_view(), name="itemingredient-list-create"),
    path("item-ingredients/<int:pk>/", ItemIngredientDetailView.as_view(), name="itemingredient-detail"),

    # Category
    path('item-category/', ItemCategoryListCreateView.as_view(), name='category-list-create'),
    path('item-categories/<int:pk>/', ItemCategoryDetailView.as_view(), name='category-detail'),

]
