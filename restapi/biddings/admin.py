from django.contrib import admin
from .models import Bidding

@admin.register(Bidding)
class BiddingAdmin(admin.ModelAdmin):
    list_display = ('id', 'auction', 'customer', 'bid_price', 'created_at')

# Register your models here.
