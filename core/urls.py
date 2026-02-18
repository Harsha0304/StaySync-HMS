from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('', lambda request: redirect('/login/')),  # ✅ ROOT FIX

    path('admin/', admin.site.urls),

    path('', include('accounts.urls')),
    path('', include('kitchen.urls')),
    path('', include('bookings.urls')),
]
