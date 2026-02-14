from django.shortcuts import render
from temu.models import CustomerName, ProductTemu

def all_orders(request):
    if request.method == "GET":
        all_orders = ProductTemu.objects.all().order_by('-id')
    return render(
        request, 
        template_name='temu/all_orders.html',
        context = {
            "all_orders" : all_orders
        }
    )

def elnura_orders(request):
    if request.method == "GET":
        all_orders = ProductTemu.objects.filter(customers__name='Elnura')
    return render(
        request, 
        template_name='temu/elnura.html',
        context = {
            "all_orders" : all_orders
        }
    )