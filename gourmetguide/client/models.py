from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class Roles(models.TextChoices):
        CUSTOMER = 'customer', 'Client'
        RESTAURANT = 'restaurant', 'Restaurant'
        DELIVERY = 'delivery', 'Livreur'
        ADMINISTRATOR = 'administrator', 'Administrateur'

    role = models.CharField(
        max_length=32,
        choices=Roles.choices,
        default=Roles.CUSTOMER,
    )
    phone_number = models.CharField(max_length=32, blank=True)
    address = models.CharField(max_length=255, blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)

    def is_customer(self) -> bool:
        return self.role == self.Roles.CUSTOMER

    def is_restaurant(self) -> bool:
        return self.role == self.Roles.RESTAURANT

    def is_delivery(self) -> bool:
        return self.role == self.Roles.DELIVERY

    def is_administrator(self) -> bool:
        return self.role == self.Roles.ADMINISTRATOR
