from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import FoodOrder

@login_required
def kitchen_dashboard(request):

    if request.user.role != 'kitchen':
        return redirect('/')

    orders = FoodOrder.objects.filter(status__in=['pending', 'preparing']).order_by('-ordered_at')

    return render(request, 'kitchen/dashboard.html', {'orders': orders})


@login_required
def update_order_status(request, order_id):

    order = get_object_or_404(FoodOrder, id=order_id)

    if request.user.role != 'kitchen':
        return redirect('/')

    if order.status == 'pending':
        order.status = 'preparing'
    elif order.status == 'preparing':
        order.status = 'served'

    order.save()

    return redirect('/kitchen-dashboard/')
