from django.shortcuts import render
from rest_framework import generics
from .models import OutletType, Language, Restaurant, Terminal, Counter, Floor, Table
from .serializer import (
    OutletTypeSerializer,
    LanguageSerializer,
    RestaurantWriteSerializer,
    RestaurantReadSerializer,
    TerminalSerializer,
    CounterSerializerRead,
    CounterSerializerWrite,
    FloorSerializerRead,
    FloorSerializerWrite,
    TableSerializer,
)

# ---------------- OutletType Views ----------------
class OutletTypeListCreateView(generics.ListCreateAPIView):
    queryset = OutletType.objects.all()
    serializer_class = OutletTypeSerializer

class OutletTypeDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = OutletType.objects.all()
    serializer_class = OutletTypeSerializer


# ---------------- Language Views ----------------
class LanguageListCreateView(generics.ListCreateAPIView):
    queryset = Language.objects.all()
    serializer_class = LanguageSerializer

class LanguageDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Language.objects.all()
    serializer_class = LanguageSerializer


# ---------------- Restaurant Views ----------------


class RestaurantListCreateView(generics.ListCreateAPIView):
    queryset = Restaurant.objects.all()

    def get_serializer_class(self):
        if self.request.method == "POST":
            return RestaurantWriteSerializer
        return RestaurantReadSerializer


class RestaurantDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Restaurant.objects.all()

    def get_serializer_class(self):
        if self.request.method in ["PUT", "PATCH"]:
            return RestaurantWriteSerializer
        return RestaurantReadSerializer



# ---------------- Terminal Views ----------------
class TerminalListCreateView(generics.ListCreateAPIView):
    queryset = Terminal.objects.all()
    serializer_class = TerminalSerializer

class TerminalDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Terminal.objects.all()
    serializer_class = TerminalSerializer


# ---------------- Counter Views ----------------
class CounterListCreateView(generics.ListCreateAPIView):
    queryset = Counter.objects.all()
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return CounterSerializerWrite
        return CounterSerializerRead
    # serializer_class = CounterSerializer

class CounterDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Counter.objects.all()
    def get_serializer_class(self):
        if self.request.method == 'PATCH':
            return CounterSerializerWrite
        return CounterSerializerRead
    # serializer_class = CounterSerializer


# ---------------- Floor Views ----------------
class FloorListCreateView(generics.ListCreateAPIView):
    queryset = Floor.objects.all()
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return FloorSerializerWrite
        return FloorSerializerRead
    # serializer_class = FloorSerializer

class FloorDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Floor.objects.all()
    def get_serializer_class(self):
        if self.request.method == 'PATCH':
            return FloorSerializerWrite
        return FloorSerializerRead
    # serializer_class = FloorSerializer


# ---------------- Table Views ----------------
class TableListCreateView(generics.ListCreateAPIView):
    queryset = Table.objects.all()
    serializer_class = TableSerializer

class TableDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Table.objects.all()
    serializer_class = TableSerializer

# Create your views here.
