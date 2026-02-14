from django.urls import path
from . import views

urlpatterns = [
    path("all_orders/", views.all_orders, name = "all_orders"),
    path("elnura_orders/", views.elnura_orders, name = "elnura"),
]