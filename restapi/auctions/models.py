from django.db import models
from products.models import Product
from customers.models import Customer

class Auction(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='auctions'
    )
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()

    winner = models.ForeignKey(
        Customer,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='won_auctions'
    )

    def __str__(self):
        return f"Auction for {self.product.name}"


# Create your models here.
