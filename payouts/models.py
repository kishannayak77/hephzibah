from django.db import models
from customers.models import Customer

class Payout(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    payout_date = models.DateField()
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2)
    month_number = models.IntegerField()
