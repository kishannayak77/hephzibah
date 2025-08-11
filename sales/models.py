from django.db import models

class SalesRepresentative(models.Model):
    sr_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    joining_date = models.DateField()
