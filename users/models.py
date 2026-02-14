from django.db import models
from django.contrib.auth.models import User

class CustomUser(User):
    photo = models.ImageField(upload_to='users/')
    phone_number = models.CharField(default="+996", max_length=15)
    GENDER = (
        ("Male", "Male"),
        ("Female", "Female")
    )
    gender = models.CharField(choices=GENDER, max_length=100)
    city = models.CharField(max_length=100)

    def __str__(self):
        return self.username
