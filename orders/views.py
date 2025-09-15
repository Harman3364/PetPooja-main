from django.shortcuts import render
from rest_framework import generics
from .models import TaxType, Tax, Order, Billing,Order, OrderItem
from .serializer import (
    TaxTypeSerializer, TaxReadSerializer,TaxWriteSerializer,
    BillingWriteSerializer,BillingReadSerializer,
    OrderWriteSerializer,OrderReadSerializer, OrderItemWriteSerializer,
    OrderItemReadSerializer
)


# ---- Order Views ----
class OrderListCreateView(generics.ListCreateAPIView):
    queryset = Order.objects.all()
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return OrderWriteSerializer
        return OrderReadSerializer

class OrderDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Order.objects.all()
    def get_serializer_class(self):
        if self.request.method == 'PATCH':
            return OrderWriteSerializer
        return OrderReadSerializer
    # serializer_class = OrderWriteSerializer


# ---- OrderItem Views ----
class OrderItemListCreateView(generics.ListCreateAPIView):
    queryset = OrderItem.objects.all()
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return OrderItemWriteSerializer
        return OrderItemReadSerializer

class OrderItemDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = OrderItem.objects.all()
    serializer_class = OrderItemWriteSerializer



# ---------------- TaxType Views ----------------
class TaxTypeListCreateView(generics.ListCreateAPIView):
    queryset = TaxType.objects.all()

    serializer_class = TaxTypeSerializer

class TaxTypeDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = TaxType.objects.all()
    serializer_class = TaxTypeSerializer


# ---------------- Tax Views ----------------
class TaxListCreateView(generics.ListCreateAPIView):
    queryset = Tax.objects.all()
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return TaxWriteSerializer
        return TaxReadSerializer
    # serializer_class = TaxSerializer

class TaxDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Tax.objects.all()
    def get_serializer_class(self):
        if self.request.method == 'PATCH':
            return TaxWriteSerializer
        return TaxReadSerializer
    # serializer_class = TaxSerializer


# ---------------- BillFormat Views ----------------
# class BillFormatListCreateView(generics.ListCreateAPIView):
#     queryset = BillFormat.objects.all()
   
#     serializer_class = BillFormatSerializer

# class BillFormatDetailView(generics.RetrieveUpdateDestroyAPIView):
#     queryset = BillFormat.objects.all()
#     serializer_class = BillFormatSerializer


# ---------------- Billing Views ----------------
class BillingListCreateView(generics.ListCreateAPIView):
    queryset = Billing.objects.all()
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return BillingWriteSerializer
        return BillingReadSerializer
    # serializer_class = BillingReadSerializer

class BillingDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Billing.objects.all()
    def get_serializer_class(self):
        if self.request.method == 'PATCH':
            return BillingWriteSerializer
        return BillingReadSerializer
    # serializer_class = BillingReadSerializer
