from django.db import models
from sales.models import SalesRepresentative

class Customer(models.Model):
    customer_id = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=100)
    purchase_date = models.DateField()
    items_purchased = models.IntegerField()
    business_amount = models.DecimalField(max_digits=12, decimal_places=2)
    sr = models.ForeignKey(SalesRepresentative, on_delete=models.SET_NULL, null=True)
    help_start_date = models.DateField(null=True, blank=True)
    months_helped = models.IntegerField(default=0)

    @property
    def helped_amount(self):
        return self.months_helped * 1000

    @property
    def to_be_helped_amount(self):
        return (self.items_purchased * 20000) - self.helped_amount
