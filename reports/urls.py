from django.urls import path
from.views import OrderReportMonthWiseView

urlpatterns = [
    path('today-orders-report/',OrderReportMonthWiseView.as_view())
]
