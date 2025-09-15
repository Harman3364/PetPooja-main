from django.shortcuts import render
from rest_framework import generics
from django.utils import timezone
from .serilizer import OrderReportMonthWise
from orders.models import Order
# Create your views here.

class OrderReportMonthWiseView(generics.ListAPIView):
    serializer_class =OrderReportMonthWise
    
    def get_queryset(self):
        today = timezone.now().date()   # get today’s date
        return Order.objects.filter(created_at__date=today)
