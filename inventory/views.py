from django.shortcuts import render
from rest_framework import generics
from inventory.models import (
    IngredientType,
    Ingredient,
    Item,
    ItemIngredient,
    ItemCategory
)
from .serializer import (
    IngredientTypeSerializer,
    IngredientSerializer,
    ItemsSerializer,
    ItemIngredientWriteSerializer,
    ItemIngredientReadSerializer,
    ItemCategorySerializer
)


# ---------------- IngredientType Views ----------------
class IngredientTypeListCreateView(generics.ListCreateAPIView):
    queryset = IngredientType.objects.all()
    serializer_class = IngredientTypeSerializer

class IngredientTypeDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = IngredientType.objects.all()
    serializer_class = IngredientTypeSerializer


# ---------------- Ingredient Views ----------------
class IngredientListCreateView(generics.ListCreateAPIView):
    queryset = Ingredient.objects.all()
    serializer_class = IngredientSerializer

class IngredientDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Ingredient.objects.all()
    serializer_class = IngredientSerializer


# ---------------- Items Views ----------------
class ItemsListCreateView(generics.ListCreateAPIView):
    queryset = Item.objects.all()
    serializer_class = ItemsSerializer

class ItemsDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Item.objects.all()
    serializer_class = ItemsSerializer
    
# ---------------- ItemIngredient Views ----------------
class ItemIngredientListCreateView(generics.ListCreateAPIView):
    queryset = ItemIngredient.objects.all()
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return ItemIngredientWriteSerializer
        return ItemIngredientReadSerializer
    # serializer_class = ItemIngredientSerializer


class ItemIngredientDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ItemIngredient.objects.all()
    def get_serializer_class(self):
        if self.request.method == 'PATCH':
            return ItemIngredientWriteSerializer
        return ItemIngredientReadSerializer
    # serializer_class = ItemIngredientSerializer

# ---------------- ItemCategory Views ----------------
class ItemCategoryListCreateView(generics.ListCreateAPIView):
    queryset = ItemCategory.objects.all()
    serializer_class = ItemCategorySerializer


class ItemCategoryDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ItemCategory.objects.all()
    serializer_class = ItemCategorySerializer
