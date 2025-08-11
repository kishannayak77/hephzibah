from django.utils.timezone import now
from .models import Customer
from django.http import JsonResponse
from django.core.serializers import serialize
import json

def customer_this_month(request):
    today = now().date()
    data = Customer.objects.filter(purchase_date__month=today.month, purchase_date__year=today.year)
    return JsonResponse(json.loads(serialize('json', data)), safe=False)

def customer_all(request):
    data = Customer.objects.all()
    return JsonResponse(json.loads(serialize('json', data)), safe=False)

def customer_by_date_range(request):
    start = request.GET.get('start')
    end = request.GET.get('end')
    data = Customer.objects.filter(purchase_date__range=[start, end])
    return JsonResponse(json.loads(serialize('json', data)), safe=False)
