from django.urls import path
from .views import kitchen_dashboard, update_order_status

urlpatterns = [
    path('kitchen-dashboard/', kitchen_dashboard, name='kitchen_dashboard'),
    path('update-order/<int:order_id>/', update_order_status, name='update_order'),
]
