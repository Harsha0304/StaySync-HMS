from django.contrib import admin
from .models import MenuCategory, MenuItem, FoodOrder, FoodOrderItem

admin.site.register(MenuCategory)
admin.site.register(MenuItem)
admin.site.register(FoodOrder)
admin.site.register(FoodOrderItem)
