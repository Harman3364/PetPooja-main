from django.urls import path
from settings.views import (
    MeasurementCategoryListCreateView, MeasurementCategoryDetailView,
    MeasurementTypeListCreateView, MeasurementTypeDetailView
)

urlpatterns = [
    # Category CRUD
    path("categories/", MeasurementCategoryListCreateView.as_view(), name="measurement-category-list-create"),
    path("categories/<int:pk>/", MeasurementCategoryDetailView.as_view(), name="measurement-category-detail"),

    # MeasurementType CRUD
    path("types/", MeasurementTypeListCreateView.as_view(), name="measurement-type-list-create"),
    path("types/<int:pk>/", MeasurementTypeDetailView.as_view(), name="measurement-type-detail"),
]
