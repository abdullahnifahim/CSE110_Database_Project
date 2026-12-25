from django.contrib import messages
from django.db import transaction
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ShipmentForm
from .models import Hub, Shipment


def shipment_list(request):
    if request.method == 'POST':
        form = ShipmentForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                shipment = form.save()
            messages.success(
                request,
                f'Shipment {shipment.tracking_code} booked successfully.',
            )
            return redirect('tracking_timeline', tracking_code=shipment.tracking_code)
    else:
        form = ShipmentForm()

    shipments = Shipment.objects.select_related('origin_hub', 'dest_hub', 'rider')

    query = request.GET.get('q', '').strip()
    status_filter = request.GET.get('status', '').strip()
    hub_filter = request.GET.get('hub', '').strip()

    if query:
        shipments = shipments.filter(
            Q(tracking_code__icontains=query)
            | Q(sender_name__icontains=query)
            | Q(receiver_name__icontains=query)
        )

    if status_filter:
        shipments = shipments.filter(status=status_filter)

    if hub_filter.isdigit():
        hub_id = int(hub_filter)
        shipments = shipments.filter(Q(origin_hub_id=hub_id) | Q(dest_hub_id=hub_id))

    context = {
        'shipments': shipments,
        'form': form,
        'hubs': Hub.objects.order_by('city', 'name'),
        'statuses': Shipment.Status.choices,
        'query': query,
        'status_filter': status_filter,
        'hub_filter': hub_filter,
    }
    return render(request, 'logistics/shipment_list.html', context)


def tracking_timeline(request, tracking_code):
    shipment = get_object_or_404(
        Shipment.objects.select_related('origin_hub', 'dest_hub', 'rider'),
        tracking_code=tracking_code,
    )
    events = shipment.events.select_related('hub').order_by('created_at', 'id')
    return render(
        request,
        'logistics/tracking_timeline.html',
        {
            'shipment': shipment,
            'events': events,
        },
    )
