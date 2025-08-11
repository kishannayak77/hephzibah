from django.utils.timezone import now
from .models import Payout
from django.http import JsonResponse
from django.core.serializers import serialize
import json
from datetime import timedelta

def get_cutoff():
    today = now().date()
    return today.replace(day=15) if today.day > 15 else today.replace(day=1) - timedelta(days=1)

def payouts_recent(request):
    cutoff = get_cutoff()
    data = Payout.objects.filter(payout_date=cutoff)
    return JsonResponse(json.loads(serialize('json', data)), safe=False)
