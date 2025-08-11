from django.http import JsonResponse
from customers.models import Customer
from sales.models import SalesRepresentative

def summary_dashboard(request):
    total_customers = Customer.objects.count()
    total_items = Customer.objects.aggregate(models.Sum('items_purchased'))['items_purchased__sum'] or 0
    total_business = Customer.objects.aggregate(models.Sum('business_amount'))['business_amount__sum'] or 0
    total_helped = sum(c.helped_amount for c in Customer.objects.all())
    total_to_be_helped = sum(c.to_be_helped_amount for c in Customer.objects.all())
    total_sr = SalesRepresentative.objects.count()

    return JsonResponse({
        "total_customers": total_customers,
        "total_items": total_items,
        "total_business_amount": total_business,
        "total_helped_amount": total_helped,
        "total_to_be_helped_amount": total_to_be_helped,
        "total_sr": total_sr,
    })
