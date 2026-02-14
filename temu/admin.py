from django.contrib import admin
from temu.models import CustomerName, ProductTemu, NumberCar, Car

admin.site.register(CustomerName)
admin.site.register(ProductTemu)
admin.site.register(Car)
admin.site.register(NumberCar)

