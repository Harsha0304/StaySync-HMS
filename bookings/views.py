from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Booking
from customers.models import Customer
from rooms.models import Room
from billing.models import Payment
from datetime import date


@login_required
def reception_dashboard(request):

    if request.user.role != 'reception':
        return redirect('/')

    active_bookings = Booking.objects.filter(booking_status='active')

    return render(request, 'bookings/reception_dashboard.html', {
        'active_bookings': active_bookings
    })


@login_required
def checkin(request):

    if request.user.role != 'reception':
        return redirect('/')

    if request.method == "POST":
        customer_id = request.POST.get("customer")
        room_id = request.POST.get("room")
        check_in = request.POST.get("check_in")
        check_out = request.POST.get("check_out")

        customer = Customer.objects.get(id=customer_id)
        room = Room.objects.get(id=room_id)

        booking = Booking.objects.create(
            customer=customer,
            room=room,
            check_in=check_in,
            check_out=check_out,
            booking_status='active'
        )

        room.status = 'occupied'
        room.save()

        Payment.objects.create(booking=booking)

        return redirect('/reception-dashboard/')

    customers = Customer.objects.all()
    rooms = Room.objects.filter(status='available')

    return render(request, 'bookings/checkin.html', {
        'customers': customers,
        'rooms': rooms
    })


@login_required
def checkout(request, booking_id):

    if request.user.role != 'reception':
        return redirect('/')

    booking = get_object_or_404(Booking, id=booking_id)
    payment = Payment.objects.get(booking=booking)

    booking.booking_status = 'completed'
    booking.room.status = 'available'

    booking.save()
    booking.room.save()

    payment.calculate_bill()

    return redirect('/reception-dashboard/')
