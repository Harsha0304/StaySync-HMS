from django.db import models
from bookings.models import Booking

class Payment(models.Model):

    STATUS_CHOICES = (
        ('paid', 'Paid'),
        ('pending', 'Pending'),
    )

    booking = models.OneToOneField(Booking, on_delete=models.CASCADE)
    total_room_cost = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    total_food_cost = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    tax = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    grand_total = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    payment_status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    paid_at = models.DateTimeField(blank=True, null=True)

    def calculate_bill(self):
        room_cost = self.booking.room.price_per_day * self.booking.total_days
        food_cost = sum(order.total_amount for order in self.booking.foodorder_set.all())

        tax_amount = (room_cost + food_cost) * 0.18

        self.total_room_cost = room_cost
        self.total_food_cost = food_cost
        self.tax = tax_amount
        self.grand_total = room_cost + food_cost + tax_amount

        self.save()

    def __str__(self):
        return f"Bill - Room {self.booking.room.room_number}"
