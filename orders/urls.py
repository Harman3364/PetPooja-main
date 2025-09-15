from django.urls import path
from .views import (
    TaxTypeListCreateView, TaxTypeDetailView,
    TaxListCreateView, TaxDetailView,
    # BillFormatListCreateView, BillFormatDetailView,
    BillingListCreateView, BillingDetailView,
    OrderListCreateView, OrderDetailView,
    OrderItemListCreateView, OrderItemDetailView
)

urlpatterns = [
    # TaxType
    path("tax-types/", TaxTypeListCreateView.as_view(), name="taxtype-list"),
    path("tax-types/<int:pk>/", TaxTypeDetailView.as_view(), name="taxtype-detail"),

    # Tax
    path("taxes/", TaxListCreateView.as_view(), name="tax-list"),
    path("taxes/<int:pk>/", TaxDetailView.as_view(), name="tax-detail"),

    # Order
    path("orders/", OrderListCreateView.as_view(), name="order-list-create"),
    path("orders/<int:pk>/", OrderDetailView.as_view(), name="order-detail"),

    # Order Items
    path("order-items/", OrderItemListCreateView.as_view(), name="orderitem-list-create"),
    path("order-items/<int:pk>/", OrderItemDetailView.as_view(), name="orderitem-detail"),
    # BillFormat
    # path("bill-formats/", BillFormatListCreateView.as_view(), name="billformat-list"),
    # path("bill-formats/<int:pk>/", BillFormatDetailView.as_view(), name="billformat-detail"),

    # Billing
    path("billings/", BillingListCreateView.as_view(), name="billing-list"),
    path("billings/<int:pk>/", BillingDetailView.as_view(), name="billing-detail"),
]
