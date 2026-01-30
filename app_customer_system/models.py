from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.


class CustomerUser(AbstractUser):
    age = models.IntegerField(null=True, blank=True)
    phone_number = models.CharField(max_length=30, blank=True)
    description = models.TextField(max_length=670)


    def __str__(self):
        return self.username