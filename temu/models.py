from django.db import models

class Car(models.Model):
    model_car = models.CharField(max_length=155)
    color = models.CharField(max_length=155)
    number_engine = models.PositiveBigIntegerField()

    def __str__(self):
        return f"{self.model_car} - {self.number_engine}"
    
class NumberCar(models.Model):
    change_car = models.OneToOneField(Car, on_delete=models.CASCADE)
    number = models.CharField(max_length=155, default = "0 KG ")

    def __str__(self):
        return f"{self.change_car} - {self.number}"



class CustomerName(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name

class ProductTemu(models.Model):
    name_product = models.CharField(max_length=255)
    image = models.ImageField(upload_to='temu/')
    customers = models.ManyToManyField(CustomerName)

    STATUS = (
        ("Collected", "Collected"),
        ("Sent", "Sent"),
        ("Got", "Got")
    )
    status = models.CharField(choices=STATUS, default="Collected", max_length=155)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name_product} ---- {', '.join(i.name for i in self.customers.all())}"
    
