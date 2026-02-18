from django.urls import path
from .views import reception_dashboard, checkin, checkout

urlpatterns = [
    path('reception-dashboard/', reception_dashboard, name='reception_dashboard'),
    path('checkin/', checkin, name='checkin'),
    path('checkout/<int:booking_id>/', checkout, name='checkout'),
]
