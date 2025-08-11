from django.urls import path
from . import views

urlpatterns = [
    path('month/', views.customer_this_month),
    path('all/', views.customer_all),
    path('filter/', views.customer_by_date_range),
]
