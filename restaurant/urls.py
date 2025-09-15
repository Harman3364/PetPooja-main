from django.urls import path
from .views import (
    OutletTypeListCreateView, OutletTypeDetailView,
    LanguageListCreateView, LanguageDetailView,
    RestaurantListCreateView, RestaurantDetailView,
    TerminalListCreateView, TerminalDetailView,
    CounterListCreateView, CounterDetailView,
    FloorListCreateView, FloorDetailView,
    TableListCreateView, TableDetailView,
)

urlpatterns = [
    # OutletType
    path('outlet-types/', OutletTypeListCreateView.as_view(), name='outlettype-list-create'),
    path('outlet-types/<int:pk>/', OutletTypeDetailView.as_view(), name='outlettype-detail'),

    # Language
    path('languages/', LanguageListCreateView.as_view(), name='language-list-create'),
    path('languages/<int:pk>/', LanguageDetailView.as_view(), name='language-detail'),

    # Restaurant
    path('restaurants/', RestaurantListCreateView.as_view(), name='restaurant-list-create'),
    path('restaurants/<int:pk>/', RestaurantDetailView.as_view(), name='restaurant-detail'),

    # Terminal
    path('terminals/', TerminalListCreateView.as_view(), name='terminal-list-create'),
    path('terminals/<int:pk>/', TerminalDetailView.as_view(), name='terminal-detail'),

    # Counter
    path('counters/', CounterListCreateView.as_view(), name='counter-list-create'),
    path('counters/<int:pk>/', CounterDetailView.as_view(), name='counter-detail'),

    # Floor
    path('floors/', FloorListCreateView.as_view(), name='floor-list-create'),
    path('floors/<int:pk>/', FloorDetailView.as_view(), name='floor-detail'),

    # Table
    path('tables/', TableListCreateView.as_view(), name='table-list-create'),
    path('tables/<int:pk>/', TableDetailView.as_view(), name='table-detail'),
]
