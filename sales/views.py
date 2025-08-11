from django.http import JsonResponse
from django.core.serializers import serialize
from .models import SalesRepresentative
import json

def sr_this_month(request):
    from django.utils.timezone import now
    today = now().date()
    data = SalesRepresentative.objects.filter(joining_date__month=today.month, joining_date__year=today.year)
    return JsonResponse(json.loads(serialize('json', data)), safe=False)

def sr_all(request):
    data = SalesRepresentative.objects.all()
    return JsonResponse(json.loads(serialize('json', data)), safe=False)

def sr_by_date_range(request):
    start = request.GET.get('start')
    end = request.GET.get('end')
    data = SalesRepresentative.objects.filter(joining_date__range=[start, end])
    return JsonResponse(json.loads(serialize('json', data)), safe=False)
