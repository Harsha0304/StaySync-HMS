from django.db import models
from customers.models import Customer
from rooms.models import Room

class Booking(models.Model):

    STATUS_CHOICES = (
        ('active', 'Active'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    )

    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField()
    total_days = models.IntegerField(blank=True, null=True)
    booking_status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')

    def save(self, *args, **kwargs):
        if self.check_in and self.check_out:
            self.total_days = (self.check_out - self.check_in).days
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.customer.full_name} - Room {self.room.room_number}"
